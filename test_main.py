import unittest
from main import saldo_kas
class T(unittest.TestCase):
    def test_kas(self): self.assertEqual(saldo_kas(500000,200000,[50000,75000]),(575000,125000))
if __name__=="__main__": unittest.main()
