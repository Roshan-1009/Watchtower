import unittest

class TestCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(2 + 3, 7)

    def test_subtraction(self):
        self.assertEqual(10 - 4, 6)

    def test_multiplication(self):
        self.assertEqual(5 * 2, 10)


if __name__ == "__main__":
    unittest.main()