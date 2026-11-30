# Challenge: Expression Tree

An arithmetic expression can be stored as a binary tree: each internal node is an operator, and each leaf is a number. For example, `((1+2)x(5-3))` is:

```
      x
    /   \
   +     -
  / \   / \
 1   2 5   3
```

In [expr_tree.py](expr_tree.py), every node's `data` is a string: an operator (`+`, `-`, `x` or `/`; **`x` is multiplication**) or the text of a number (e.g. `"15"`, `"-3"`, `"2.5"`).

## What to implement

Each part has recursive helpers, described in detail in their docstrings. You can work on them in this order:

### 1. `compute()`

Return the value of the expression.
- A leaf becomes an `int` if its text has no `.` (`"15"` → `15`), otherwise a `float` (`"2.5"` → `2.5`).
- `/` is normal division, so `(5/2)` is `2.5`.
- Raise a `ValueError` for an empty tree or an unknown operator. Dividing by zero raises Python's `ZeroDivisionError`.

### 2. `print_expression()`

Print the expression with brackets around every operation, no spaces, and a newline at the end, e.g. `((1+2)x(5-3))`. Numbers are printed exactly as they are stored. An empty tree prints just a newline.

`initialize_simple_example()` and `initialize_complex_example()` build trees by hand so you can test parts 1 and 2 before writing the parser.

### 3. Parsing: `ExprTree(expression)`

The constructor turns a string into a tree. A **well-formed** expression is either:
- a **number**: an optional `-` sign, then digits with at most one `.` (e.g. `5`, `-3`, `2.5`), or
- **`(left op right)`**: where `left` and `right` are well-formed expressions and `op` is one of `+ - x /`.

Rules:
- Every operation has **exactly one** pair of brackets.
- Whitespace is ignored, so `( 1 + 2 )` is the same as `(1+2)`.
- A `-` directly before a number is a negative sign, so `(3--2)` means 3 minus −2.
- No expression (`ExprTree()`) gives an empty tree.

Anything else raises a `ValueError`, for example:

| Expression | Problem |
|---|---|
| `1+2` | missing brackets |
| `((1+2))`, `(5)` | extra brackets |
| `(1+2` | missing `)` |
| `(1+)` | missing number |
| `(1*2)` | `*` is not an operator (use `x`) |
| `(1+2)3` | extra characters after the expression |
| `1.2.3`, `abc` | not a number |

**How to approach it:** `_parse_rec(expression, i)` parses one expression starting at index `i` and returns a tuple `(node, next_i)`. Returning the next index tells the caller where to continue. A number is the base case. A `(` starts the recursive case: parse the left side, read the operator, parse the right side, then expect a `)`. The docstrings walk through each step.

A good check: printing a parsed expression should give back the original expression without its spaces.

## Running

```
python -m challenges.expr_tree.expr_tree
python -m unittest tests.challenges.expr_tree.test_expr_tree
```
