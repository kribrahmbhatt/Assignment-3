import unittest
from io import StringIO
import sys
from challenges.print_stars.print_stars_pyramid import print_stars_pyramid_iterative, print_stars_pyramid_recursive, print_stars_centerpyramid_iterative, print_stars_centerpyramid_recursive 


class TestPrintStarsPyramidIterative(unittest.TestCase):
    def setUp(self):
        """Capture print output"""
        self.old_stdout = sys.stdout
        sys.stdout = StringIO()
    
    def tearDown(self):
        """Restore stdout"""
        sys.stdout = self.old_stdout
    
    def get_output(self):
        return sys.stdout.getvalue()
    
    def test_height_5(self):
        print_stars_pyramid_iterative(5)
        expected_output = "*\n**\n***\n****\n*****\n"
        self.assertEqual(self.get_output(), expected_output)
    
    def test_height_0(self):
        print_stars_pyramid_iterative(0)
        self.assertEqual(self.get_output(), "")
    
    def test_height_1(self):
        print_stars_pyramid_iterative(1)
        self.assertEqual(self.get_output(), "*\n")
    
    def test_height_3(self):
        print_stars_pyramid_iterative(3)
        expected_output = "*\n**\n***\n"
        self.assertEqual(self.get_output(), expected_output)
    
    def test_height_negative(self):
        print_stars_pyramid_iterative(-3)
        self.assertEqual(self.get_output(), "")

class TestPrintStarsPyramidRecursive(unittest.TestCase):
    def setUp(self):
        """Capture print output"""
        self.old_stdout = sys.stdout
        sys.stdout = StringIO()
    
    def tearDown(self):
        """Restore stdout"""
        sys.stdout = self.old_stdout
    
    def get_output(self):
        return sys.stdout.getvalue()
    
    def test_height_5(self):
        print_stars_pyramid_recursive(5)
        expected_output = "*\n**\n***\n****\n*****\n"
        self.assertEqual(self.get_output(), expected_output)
    
    def test_height_0(self):
        print_stars_pyramid_recursive(0)
        self.assertEqual(self.get_output(), "")
    
    def test_height_1(self):
        print_stars_pyramid_recursive(1)
        self.assertEqual(self.get_output(), "*\n")
    
    def test_height_3(self):
        print_stars_pyramid_recursive(3)
        expected_output = "*\n**\n***\n"
        self.assertEqual(self.get_output(), expected_output)
    
    def test_height_negative(self):
        print_stars_pyramid_recursive(-3)
        self.assertEqual(self.get_output(), "")


class TestPrintStarsCenterPyramidIterative(unittest.TestCase):
    def setUp(self):
        """Capture print output"""
        self.old_stdout = sys.stdout
        sys.stdout = StringIO()
    
    def tearDown(self):
        """Restore stdout"""
        sys.stdout = self.old_stdout
    
    def get_output(self):
        return sys.stdout.getvalue()
    
    def test_height_5(self):
        print_stars_centerpyramid_iterative(5)
        expected_output = "    * \n   * * \n  * * * \n * * * * \n* * * * * \n"
        self.assertEqual(self.get_output(), expected_output)
    
    def test_height_0(self):
        print_stars_centerpyramid_iterative(0)
        self.assertEqual(self.get_output(), "")
    
    def test_height_1(self):
        print_stars_centerpyramid_iterative(1)
        self.assertEqual(self.get_output(), "* \n")
    
    def test_height_3(self):
        print_stars_centerpyramid_iterative(3)
        expected_output = "  * \n * * \n* * * \n"
        self.assertEqual(self.get_output(), expected_output)
    
    def test_height_negative(self):
        print_stars_centerpyramid_iterative(-3)
        self.assertEqual(self.get_output(), "")

class TestPrintStarsCenterPyramidRecursive(unittest.TestCase):
    def setUp(self):
        """Capture print output"""
        self.old_stdout = sys.stdout
        sys.stdout = StringIO()
    
    def tearDown(self):
        """Restore stdout"""
        sys.stdout = self.old_stdout
    
    def get_output(self):
        return sys.stdout.getvalue()
    
    def test_height_5(self):
        print_stars_centerpyramid_recursive(5)
        expected_output = "    * \n   * * \n  * * * \n * * * * \n* * * * * \n"
        self.assertEqual(self.get_output(), expected_output)
    
    def test_height_0(self):
        print_stars_centerpyramid_recursive(0)
        self.assertEqual(self.get_output(), "")
    
    def test_height_1(self):
        print_stars_centerpyramid_recursive(1)
        self.assertEqual(self.get_output(), "* \n")
    
    def test_height_3(self):
        print_stars_centerpyramid_recursive(3)
        expected_output = "  * \n * * \n* * * \n"
        self.assertEqual(self.get_output(), expected_output)
    
    def test_height_negative(self):
        print_stars_centerpyramid_recursive(-3)
        self.assertEqual(self.get_output(), "")


if __name__ == '__main__':
    unittest.main()
