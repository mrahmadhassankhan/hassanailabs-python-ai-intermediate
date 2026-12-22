import unittest

from client import label


class LabelTests(unittest.TestCase):              # the older unittest style: pytest runs it too
    def test_billing(self):
        self.assertEqual(label("I was charged twice"), "billing")

    def test_other(self):
        self.assertIn(label("hello"), ["other"])
