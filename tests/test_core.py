import unittest, core
class T(unittest.TestCase):
    def test_ok(self):
        self.assertTrue(core.iban_valid('GB82 WEST 1234 5698 7654 32'))
if __name__=='__main__': unittest.main()
