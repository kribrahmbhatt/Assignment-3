import unittest
import io
import os
from contextlib import redirect_stdout
from challenges.crawl import crawl as crawl_module
from challenges.crawl.crawl import crawl

# the test directory that ships with the challenge
TEST_DIRECTORY = os.path.join(os.path.dirname(os.path.abspath(crawl_module.__file__)), "test_directory")


def crawl_output(path):
    """Runs crawl(path) and returns everything it printed."""
    f = io.StringIO()
    with redirect_stdout(f):
        crawl(path)
    return f.getvalue()


class TestCrawl(unittest.TestCase):

    def test_full_test_directory(self):
        """Typical: crawl the whole test directory (entries in sorted order)"""
        expected = (
            "test_directory\n"
            "\tcrawl_files1.py\n"
            "\tcrawl_files2.py\n"
            "\tdir1\n"
            "\t\tgoodnightmoon.py\n"
            "\t\thelloworld.py\n"
            "\tdir2\n"
            "\t\tthe_secret_art_of_recursive_programming.txt\n"
            "\tfile1.py\n"
            "\tfile2.py\n"
        )
        self.assertEqual(crawl_output(TEST_DIRECTORY), expected)

    def test_subdirectory(self):
        """Typical: crawl a subdirectory on its own (it becomes the top level)"""
        expected = (
            "dir1\n"
            "\tgoodnightmoon.py\n"
            "\thelloworld.py\n"
        )
        self.assertEqual(crawl_output(os.path.join(TEST_DIRECTORY, "dir1")), expected)

    def test_single_file(self):
        """Edge case: crawling a single file prints only its name"""
        path = os.path.join(TEST_DIRECTORY, "dir2", "the_secret_art_of_recursive_programming.txt")
        self.assertEqual(crawl_output(path), "the_secret_art_of_recursive_programming.txt\n")

    def test_trailing_slash(self):
        """Edge case: a trailing slash on the path still prints the directory name"""
        expected = (
            "dir2\n"
            "\tthe_secret_art_of_recursive_programming.txt\n"
        )
        self.assertEqual(crawl_output(os.path.join(TEST_DIRECTORY, "dir2") + os.sep), expected)


if __name__ == "__main__":
    unittest.main()
