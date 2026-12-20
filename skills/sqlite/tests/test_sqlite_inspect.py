import importlib.util
import json
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT=Path(__file__).resolve().parents[1]/'scripts/sqlite_inspect.py'
spec=importlib.util.spec_from_file_location('inspect_db',SCRIPT)
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

class InspectionTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)/'sample #1.db'
        with sqlite3.connect(self.path) as db:
            db.executescript("CREATE TABLE amenities_features(id INTEGER PRIMARY KEY, slug TEXT UNIQUE); CREATE INDEX idx_amenity_feature_slug ON amenities_features(slug); INSERT INTO amenities_features VALUES (1,'x'),(2,NULL),(3,''); CREATE TABLE child(id INTEGER PRIMARY KEY, parent INTEGER REFERENCES amenities_features(id)); INSERT INTO child VALUES(1,99); CREATE TABLE \"odd name\"(\"odd\"\"column\" TEXT);")
    def call(self,*args):
        r=subprocess.run([sys.executable,str(SCRIPT),args[0],str(self.path),*args[1:]],capture_output=True,text=True); return r.returncode,json.loads(r.stdout)
    def test_inventory(self):
        code,r=self.call('inventory'); self.assertEqual(code,0); self.assertEqual(len(r['tables']),3); self.assertTrue(any(t['name']=='odd name' for t in r['tables']))
    def test_audit(self):
        code,r=self.call('audit'); self.assertEqual(code,0); self.assertTrue(any(x['object']=='idx_amenity_feature_slug' for x in r['findings'])); self.assertFalse(any('sqlite_autoindex' in x['object'] for x in r['findings']))
    def test_profile(self):
        code,r=self.call('profile','--table','amenities_features','--allow-scan'); self.assertEqual(code,0); self.assertEqual(r['rows'],3); self.assertEqual(r['columns'][1]['nulls'],1); self.assertEqual(r['columns'][1]['blank_text'],1)
    def test_scan_gate(self):
        self.assertEqual(self.call('profile','--table','amenities_features')[0],2)
    def test_integrity(self):
        code,r=self.call('integrity','--allow-scan'); self.assertEqual(code,1); self.assertEqual(r['foreign_key_violation_count'],1)
    def test_compare(self):
        code,r=self.call('compare','--other',str(self.path)); self.assertEqual(code,0); self.assertEqual(r['changed'],[])
    def test_readonly(self):
        before=self.path.read_bytes(); self.call('inventory'); self.call('audit'); self.assertEqual(before,self.path.read_bytes()); db=m.connect(self.path)
        try:
            with self.assertRaises(sqlite3.Error):db.execute('DELETE FROM amenities_features')
        finally: db.close()
    def test_missing(self):
        missing=self.path.parent/'missing.db'; r=subprocess.run([sys.executable,str(SCRIPT),'inventory',str(missing)],capture_output=True,text=True); self.assertEqual(r.returncode,2); self.assertFalse(missing.exists())
    def test_identifier(self):
        self.assertEqual(m.ident('x"y'),'"x""y"')
        self.assertEqual(self.call('profile','--table','missing','--allow-scan')[0],2)
if __name__=='__main__': unittest.main()
