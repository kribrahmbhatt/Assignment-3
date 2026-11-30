# Challenge: Crawl (debugging)

[crawl.py](crawl.py) contains a recursive function that is supposed to print a directory tree, but **it has bugs**. Your job is to find and fix them. You should not need to rewrite the function; the fixes are small.

## What it should do

`crawl(path)` prints the name of the file or directory at `path`. If it's a directory, it then prints everything inside it, indented by one more tab for each level. Entries are printed in sorted order, and hidden files (names starting with `.`) are skipped.

For the [test_directory/](test_directory/) folder that comes with this challenge, the correct output is (each level is indented by one tab):

```
test_directory
	crawl_files1.py
	crawl_files2.py
	dir1
		goodnightmoon.py
		helloworld.py
	dir2
		the_secret_art_of_recursive_programming.txt
	file1.py
	file2.py
```

Only the last part of each path is printed (`helloworld.py`, not `.../test_directory/dir1/helloworld.py`).

## Tips

- Run the file and compare its output with the expected output above. Which entries are missing?
- Inside `_crawl_helper`, print or inspect `file_name` at each call (or use the VS Code debugger). Is it the path you expect?
- Read the documentation for `os.listdir`, `os.path.join` and `os.path.basename`. What does `os.listdir` return?
- Fixing one bug may reveal the next one.

## Running

```
python -m challenges.crawl.crawl
python -m unittest tests.challenges.crawl.test_crawl
```
