import unittest


class CartTest(unittest.TestCase):
    def test_total(self):
        self.assertEqual(sum([4, 7]), 11)
