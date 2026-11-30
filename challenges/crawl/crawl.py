import os
import os.path


def crawl(file_name):
    """
    Prints the directory tree starting at file_name.
    Each file or directory name is printed on its own line, indented by one
    tab for each level below the starting point. Entries are printed in sorted
    order, and hidden entries (names starting with '.') are skipped.

    Example: crawl("challenges/crawl/test_directory") prints
    test_directory
    	crawl_files1.py
    	...
    	dir1
    		goodnightmoon.py
    		helloworld.py
    	...

    :param file_name: path to a file or directory
    """
    # normpath removes any trailing slash, so basename gives the last name in the path
    _crawl_helper(os.path.normpath(file_name), "")


def _crawl_helper(file_name, indent):
    """
    Recursive helper for crawl.

    :param file_name: path to the current file or directory
    :param indent: the indentation (tabs) for the current level
    """
    print(indent + file_name)
    # base case
    if os.path.isfile(file_name):
        return
    # recursive case
    elif os.path.isdir(file_name):
        for sub_file_name in sorted(os.listdir(file_name)):
            if sub_file_name.startswith("."):
                continue  # skip hidden files such as .DS_Store
            _crawl_helper(sub_file_name, indent + "\t")


if __name__ == "__main__":
    # the test directory is next to this file, so this works from any working directory
    crawl(os.path.join(os.path.dirname(os.path.abspath(__file__)), "test_directory"))
