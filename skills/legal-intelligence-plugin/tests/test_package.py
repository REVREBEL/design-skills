import unittest, json, re, pathlib, hashlib, xml.etree.ElementTree as ET
import yaml
ROOT=pathlib.Path(__file__).resolve().parents[1]
class Package(unittest.TestCase):
    def test_discovery(self):
        files=list((ROOT/'skills').rglob('SKILL.md')); self.assertEqual(len(files),14)
        for f in files:
            self.assertEqual(f.parent.parent,ROOT/'skills')
            m=yaml.safe_load(f.read_text().split('---',2)[1]); self.assertEqual(m['name'],f.parent.name)
            self.assertRegex(m['name'],r'^[a-z0-9]+(?:-[a-z0-9]+)*$'); self.assertLessEqual(len(m['description']),1024)
    def test_metadata(self):
        for d in (ROOT/'skills').iterdir():
            a=yaml.safe_load((d/'agents/openai.yaml').read_text())['interface']
            for k in ['icon_small','icon_large']: ET.parse(d/a[k])
    def test_contract(self):
        source=(ROOT/'shared/operating-contract.md').read_bytes()
        for d in (ROOT/'skills').iterdir(): self.assertEqual((d/'references/operating-contract.md').read_bytes(),source)
    def test_router_links(self):
        from urllib.parse import unquote
        for f in (ROOT/'skills').glob('*/SKILL.md'):
            for target in re.findall(r'\]\(([^)]+)\)',f.read_text()): self.assertTrue((f.parent/unquote(target)).is_file(),str(f)+': '+target)
    def test_manifests(self):
        for f in ['plugin.json','.codex-plugin/plugin.json','.claude-plugin/plugin.json']:
            self.assertEqual(json.loads((ROOT/f).read_text())['name'],'legal-intelligence')
    def test_evals(self):
        data=json.loads((ROOT/'evals/evals.json').read_text())['evals']; self.assertEqual(len(data),len({x['id'] for x in data}))
        self.assertEqual({x['expected_skill'] for x in data if x['expected_skill']!='none'},{p.name for p in (ROOT/'skills').iterdir()})
    def test_legal_library(self):
        d=ROOT/'skills/illinois-human-rights'; self.assertEqual(len(list((d/'lookup').iterdir())),4); self.assertEqual(len(list((d/'references').glob('*.md'))),10)
if __name__=='__main__': unittest.main()
