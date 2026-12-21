import unittest
from decimal import Decimal
from rentals.fees import quote
from rentals.slots import available
from rentals.reports import export_confirmed

class Examples(unittest.TestCase):
    def test_base_quote(self):self.assertEqual(quote(12,2,20,0),Decimal('44.00'))
    def test_empty_slots(self):self.assertTrue(available('2026-12-11T09:00','2026-12-11T10:00',[]))
    def test_empty_export(self):self.assertEqual(export_confirmed([]),'id,name,start,end\n')

if __name__=='__main__':unittest.main()
