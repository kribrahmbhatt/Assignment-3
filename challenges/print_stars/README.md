# Challenge: Print Stars

Practise recursion by rewriting loop-based functions as recursive ones. Each file has a working **iterative** version for you to compare against.

## What to implement

In [print_stars.py](print_stars.py):

- `print_stars_recursive(n)`: prints `n` stars on one line, then a newline. If `n` is 0 or negative, it prints only the newline.

In [print_stars_pyramid.py](print_stars_pyramid.py):

- `print_stars_pyramid_recursive(n)`: prints a pyramid of height `n`, with row `i` containing `i` stars:
  ```
  *
  **
  ***
  ```
- `print_stars_centerpyramid_recursive(n)`: prints a centered pyramid of height `n`. Row `i` has `n - i` spaces, then `i` copies of `"* "` (a star followed by a space, so every row ends with a space):
  ```
    * 
   * * 
  * * * 
  ```
- The helpers `_print_repeated_rec`, `_print_stars_pyramid_rec` and `_print_stars_centerpyramid_rec`. Their docstrings describe how they fit together: one recursion prints each **line**, and another works through each **row** of the pyramid, counting up from row 1 to row `n`.

A pyramid with a height of 0 or less prints nothing.

## Requirements

- Use recursion, not loops (`for` or `while`).
- Don't build a row with string multiplication (e.g. `"*" * n`). Printing the row recursively is part of the exercise.
- The output must match exactly, including spaces at the end of lines and newlines.

## Running

```
python -m challenges.print_stars.print_stars
python -m challenges.print_stars.print_stars_pyramid
python -m unittest tests.challenges.print_stars.test_print_stars tests.challenges.print_stars.test_print_stars_pyramid
```
