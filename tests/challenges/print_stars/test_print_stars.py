import unittest
from io import StringIO
import sys
from challenges.print_stars.print_stars import print_stars_iterative, print_stars_recursive


class TestPrintStarsIterative(unittest.TestCase):
    def setUp(self):
        """Capture print output"""
        self.old_stdout = sys.stdout
        sys.stdout = StringIO()
    
    def tearDown(self):
        """Restore stdout"""
        sys.stdout = self.old_stdout
    
    def get_output(self):
        return sys.stdout.getvalue()
    
    def test_positive_number(self):
        print_stars_iterative(5)
        self.assertEqual(self.get_output(), "*****\n")
    
    def test_zero(self):
        print_stars_iterative(0)
        self.assertEqual(self.get_output(), "\n")
    
    def test_one(self):
        print_stars_iterative(1)
        self.assertEqual(self.get_output(), "*\n")
    
    def test_large_number(self):
        print_stars_iterative(10)
        self.assertEqual(self.get_output(), "*" * 10 + "\n")
    
    def test_negative_number(self):
        print_stars_iterative(-5)
        self.assertEqual(self.get_output(), "\n")


class TestPrintStarsRecursive(unittest.TestCase):
    def setUp(self):
        """Capture print output"""
        self.old_stdout = sys.stdout
        sys.stdout = StringIO()
    
    def tearDown(self):
        """Restore stdout"""
        sys.stdout = self.old_stdout
    
    def get_output(self):
        return sys.stdout.getvalue()
    
    def test_positive_number(self):
        print_stars_recursive(5)
        self.assertEqual(self.get_output(), "*****\n")
    
    def test_zero(self):
        print_stars_recursive(0)
        self.assertEqual(self.get_output(), "\n")
    
    def test_one(self):
        print_stars_recursive(1)
        self.assertEqual(self.get_output(), "*\n")
    
    def test_large_number(self):
        print_stars_recursive(10)
        self.assertEqual(self.get_output(), "*" * 10 + "\n")
    
    def test_negative_number(self):
        print_stars_recursive(-5)
        self.assertEqual(self.get_output(), "\n")


if __name__ == '__main__':
    unittest.main()