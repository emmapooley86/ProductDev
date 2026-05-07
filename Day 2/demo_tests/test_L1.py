import unittest
from calculator import Calculator

class TestOperations(unittest.TestCase):
    def test_sum(self):
        calc = Calculator(8,2)
        self.assertEqual(calc.get_sum(),10,"The answer was not 10.")

if __name__ == "__main__":
    unittest.main()


class TestOperations(unittest.TestCase):
    def test_div(self):
        calc = Calculator(8,2)
        self.assertEqual(calc.get_div(),4,"The answer was not 4.")

if __name__ == "__main__":
    unittest.main()

class TestOperations(unittest.TestCase):
    def test_diff(self):
        calc = Calculator(8,2)
        self.assertEqual(calc.test_diff(),6,"The answer was not 6.")
    

if __name__ == "__main__":
    unittest.main()