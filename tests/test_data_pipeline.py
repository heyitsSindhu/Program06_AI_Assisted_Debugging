import unittest
from decimal import Decimal
from fixed_code.data_pipeline_fixed import add_record,parse_amount,extract_code
class Tests(unittest.TestCase):
 def test_fresh_default(self):
  self.assertEqual(add_record(1),[1]);self.assertEqual(add_record(2),[2])
 def test_amount(self): self.assertEqual(parse_amount('1,200.50'),Decimal('1200.50'))
 def test_invalid(self):
  with self.assertRaises(ValueError): parse_amount('bad')
 def test_code(self): self.assertEqual(extract_code('Ticket ABC-123'),'ABC-123')
if __name__=='__main__': unittest.main()
