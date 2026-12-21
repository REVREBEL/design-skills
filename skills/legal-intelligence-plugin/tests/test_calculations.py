import unittest, importlib.util
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'skills/legal-calculations/scripts/reconcile.py'
spec=importlib.util.spec_from_file_location('reconcile',p)
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
class Calculations(unittest.TestCase):
    def test_settlement(self): self.assertEqual(m.money('10000',['3000','500'])['net'],'6500')
    def test_decimal(self): self.assertEqual(m.money('0.30',['0.10','0.20'])['net'],'0.00')
    def test_nonfinite(self):
        with self.assertRaises(ValueError): m.money('NaN',[])
    def test_negative(self):
        with self.assertRaises(ValueError): m.money('100',['-10'])
    def test_interval(self): self.assertEqual(m.interval('2026-05-01','2026-05-11')['elapsed_days'],10)
    def test_leap_day(self): self.assertEqual(m.add_days('2024-02-28',1)['calendar_date'],'2024-02-29')
    def test_scope(self): self.assertIn('not a legal deadline',m.add_days('2026-05-01',10)['scope'])
