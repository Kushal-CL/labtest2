import unittest

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

class Test_case(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(20, 20), 40)

    def test_subtract(self):
        self.assertEqual(subtract(20, 10), 10)

    def test_multiply(self):
        self.assertEqual(multiply(5, 4), 20)

if __name__ == "__main__":
    print("Student Calculator")
    print("20+20:", add(20, 20))
    print("20-10:", subtract(20, 10))
    print("5*4:", multiply(5, 4))
    unittest.main(argv=['first-arg-is-ignored'], exit=False)
  
