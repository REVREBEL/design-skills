"""Local, authentication-gated API for deterministic legal research helpers.

No remote legal search or citator connection is provided by this server.
Set LEGAL_RESEARCH_API_TOKEN to enable POST requests. Bind loopback by default.
"""
import hmac
import json
import logging
import os
import sys
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse
from orchestrator import LegalResearchOrchestrator as Engine

ROOT = Path(__file__).resolve().parent.parent
MAX_BYTES = 64 * 1024
ROUTES = {
    '/queries/engineer': (Engine.engineer_query_bundle, ('legal_issue', 'target_jurisdiction')),
    '/authority/scrutinize': (Engine.audit_authority, ('citation', 'case_name', 'issuing_court', 'decision_date', 'target_venue', 'is_direct_appellate_line', 'is_highest_court_of_jurisdiction')),
    '/argument/analyze': (Engine.analyze_argument, ('text_or_opinion', 'source_citation')),
    '/creac/synthesize': (Engine.synthesize_creac, ('issue_subheading', 'conclusion_upfront', 'statutory_baseline', 'appellate_standards', 'controlling_cases', 'factual_analogies', 'factual_distinctions', 'restated_conclusion')),
}
SCHEMAS = {
    '/queries/engineer': 'query_bundle_schema.json',
    '/authority/scrutinize': 'authority_audit_schema.json',
    '/argument/analyze': 'argument_analysis_schema.json',
    '/creac/synthesize': 'creac_schema.json'
}


class LegalResearchAPIHandler(BaseHTTPRequestHandler):
    def _reply(self, code, data):
        body = json.dumps(data).encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(body)

    def _authorized(self):
        secret = os.environ.get('LEGAL_RESEARCH_API_TOKEN', '')
        value = self.headers.get('Authorization', '')
        return bool(secret) and hmac.compare_digest(value, 'Bearer ' + secret)

    def do_OPTIONS(self):
        self._reply(405, {'error': 'CORS preflight not enabled'})

    def do_GET(self):
        path = urlparse(self.path).path
        if path in ('/', '/health'):
            self._reply(200, {'status': 'healthy', 'service': 'legal-research-skill-api',
                              'version': '3.0.0', 'research_connectors': 'not configured'})
        elif path == '/openapi.yaml':
            if not self._authorized():
                self._reply(401, {'error': 'Unauthorized'})
                return
            filename = ROOT / 'openapi.yaml'
            try:
                content = filename.read_bytes()
            except OSError:
                self._reply(404, {'error': 'Document not available'})
                return
            self.send_response(200)
            self.send_header('Content-Type', 'application/yaml' if path.endswith('.yaml') else 'application/json')
            self.send_header('Content-Length', str(len(content)))
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.end_headers()
            self.wfile.write(content)
        else:
            self._reply(404, {'error': 'Endpoint not found'})

    def do_POST(self):
        if not self._authorized():
            self._reply(401, {'error': 'Unauthorized'})
            return
        path = urlparse(self.path).path
        if path not in ROUTES:
            self._reply(404, {'error': 'Endpoint not found'})
            return
        if self.headers.get('Content-Type', '').split(';')[0].strip().lower() != 'application/json':
            self._reply(415, {'error': 'Content-Type must be application/json'})
            return
        try:
            length = int(self.headers.get('Content-Length', '-1'))
        except ValueError:
            length = -1
        if length < 0:
            self._reply(411, {'error': 'Valid Content-Length required'})
            return
        if length > MAX_BYTES:
            self._reply(413, {'error': 'Request body too large'})
            return
        try:
            payload = json.loads(self.rfile.read(length))
            if not isinstance(payload, dict):
                raise ValueError('JSON object required')
            func, required = ROUTES[path]
            missing = [key for key in required if key not in payload]
            if missing:
                raise ValueError('Missing required fields: ' + ', '.join(missing))
            # Disallow unknown arguments, especially flags purporting to supply verified results.
            import inspect
            known = set(inspect.signature(func).parameters)
            unknown = set(payload) - known
            if unknown:
                raise ValueError('Unknown fields: ' + ', '.join(sorted(unknown)))
            result = func(**payload)
            try:
                import jsonschema
            except ImportError:
                # Never silently skip output validation in the HTTP service.
                self._reply(503, {'error': 'Server dependency jsonschema not installed'})
                return
            schema = json.loads((ROOT / 'schemas' / SCHEMAS[path]).read_text(encoding='utf-8'))
            jsonschema.validate(result, schema)
        except (ValueError, TypeError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            self._reply(400, {'error': str(exc)[:250]})
            return
        except Exception:
            logging.exception('Request processing failed')
            self._reply(500, {'error': 'Internal server error'})
            return
        self._reply(200, result)


def run_server(port=8080, host='127.0.0.1'):
    if not os.environ.get('LEGAL_RESEARCH_API_TOKEN'):
        raise RuntimeError('LEGAL_RESEARCH_API_TOKEN must be set before starting API')
    if host not in ('127.0.0.1', '::1', 'localhost') and not os.environ.get('LEGAL_RESEARCH_ALLOW_REMOTE') == '1':
        raise RuntimeError('Remote binding requires LEGAL_RESEARCH_ALLOW_REMOTE=1 and a trusted TLS reverse proxy')
    with ThreadingHTTPServer((host, port), LegalResearchAPIHandler) as server:
        print(f'Legal Research API running on {host}:{server.server_port}')
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == '__main__':
    run_server(int(sys.argv[1]) if len(sys.argv) > 1 else 8080,
               os.environ.get('LEGAL_RESEARCH_HOST', '127.0.0.1'))
