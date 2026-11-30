OPERATORS = "+-x/"  # x is multiplication


class ExprTreeNode:
    """A Node for an ExprTree

    data is a string: either an operator ('+', '-', 'x' or '/') for an internal node,
    or the text of a number (e.g. '15', '-3' or '2.5') for a leaf.
    """

    def __init__(self, data : str, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


class ExprTree:
    """A Tree representing a specific arithmetic expression

    Every internal node is an operator with exactly two children, and every leaf is a number.
    For example, ((1+2)x(5-3)) is stored as:
              x
            /   \\
           +     -
          / \\   / \\
         1   2 5   3
    """

    def __init__(self, expression=""):
        """ Creates a tree representation of a fully bracketed expression
        Supports the following operations: +, -, x, /
        Numbers can be positive or negative integers or floats

        Parameters
        expression: optional string representing a fully bracketed expression

        Raises a ValueError if the expression is not a well-formed expression.

        A well-formed expression is either:
        - a number, e.g. 5, -3 or 2.5 (an optional '-' sign, then digits with at most one '.'), or
        - (left op right), where left and right are well-formed expressions and op is
          one of + - x /, e.g. (1+2) or ((1+2)x(5-3)).
        Every operation has exactly one pair of brackets around it, so 1+2 (no brackets)
        and ((1+2)) (extra brackets) are not well-formed. Whitespace is ignored, so
        ( 1 + 2 ) is the same as (1+2). A '-' directly before a number is a negative sign,
        so (3--2) means 3 minus -2.
        If no expression is given, the tree is empty.
        """
        self._root = None

        if expression:
            self._root = self._parse(expression)

    def _parse(self, expression : str) -> ExprTreeNode:
        """ Parses a whole expression string and returns the root of its tree.
        Raises a ValueError if the expression is not well-formed.

        Hint: first remove all whitespace (e.g. "".join(expression.split())). Then call
        _parse_rec starting at index 0. It returns the root and the index just after the
        expression it read. If that index is not the end of the string, there are extra
        characters after the expression, e.g. (1+2)3, so raise a ValueError.
        """
        raise NotImplementedError("TODO: implement this method")

    def _parse_rec(self, expression : str, i : int) -> tuple:
        """ Recursive helper that parses ONE expression starting at index i.
        Returns a tuple (node, next_i): the root of the tree for that expression,
        and the index of the first character after it.
        Raises a ValueError if there is no well-formed expression starting at index i.

        Hint: look at the character at index i.
        - If it is '(', this is an operation (left op right):
          1. parse the left expression recursively, starting at i + 1
          2. check that the next character is an operator, and remember it
          3. parse the right expression recursively, starting just after the operator
          4. check that the next character is ')'
          5. return a new operator node with the two subtrees, and the index after the ')'
        - Otherwise, it must be a number (base case): use _parse_number.
        Remember to raise a ValueError if you run off the end of the string.
        """
        raise NotImplementedError("TODO: implement this method")

    def _parse_number(self, expression : str, i : int) -> tuple:
        """ Reads a number starting at index i: an optional '-' sign, then digits
        with at most one '.'. Returns a tuple (leaf_node, next_i): a leaf node whose
        data is the number's text (e.g. '-2.5'), and the index of the first character
        after the number.
        Raises a ValueError if there is no valid number at index i.

        Hint: move forward while the characters are digits or '.'. To check that the
        text is a valid number, try float(text) and let it raise a ValueError.
        """
        raise NotImplementedError("TODO: implement this method")

    def initialize_simple_example(self):
        self._root = ExprTreeNode('+')
        self._root.left = ExprTreeNode('1')
        self._root.right = ExprTreeNode('2')

    def initialize_complex_example(self):
        self._root = ExprTreeNode('x')

        self._root.left = ExprTreeNode('+')
        self._root.right = ExprTreeNode('-')

        self._root.left.left = ExprTreeNode('1')
        self._root.left.right = ExprTreeNode('2')
        self._root.right.left = ExprTreeNode('5')
        self._root.right.right = ExprTreeNode('3')

    def compute(self):
        """ Compute the value of the expression represented by the expression tree.

        Leaves are converted to numbers: an int if the text has no '.', e.g. '15' -> 15,
        otherwise a float, e.g. '2.5' -> 2.5. Division always uses /, so (5/2) is 2.5.
        Raises a ValueError if the tree is empty or contains an unknown operator.
        Dividing by zero raises a ZeroDivisionError (Python's own error).
        """
        raise NotImplementedError("TODO: implement this method")

    def _compute_rec(self, node : ExprTreeNode):
        """ Recursive helper that computes the value of the subtree rooted at node.

        Hint: a leaf (no children) is the base case. For an operator node, compute
        the left and right subtrees recursively, then combine them.
        """
        raise NotImplementedError("TODO: implement this method")

    def print_expression(self):
        """ Print the expression represented by the expression tree in infix notation
            with parentheses around each binary operation.

            There are no spaces, numbers are printed exactly as they are stored, and
            the expression is followed by a newline. For example, the complex example
            prints ((1+2)x(5-3)). An empty tree prints just a newline.

            Hint: use a recursive helper that prints each piece with print(..., end=""),
            then print the newline once at the end.
        """
        raise NotImplementedError("TODO: implement this method")

    def _print_expression_rec(self, node : ExprTreeNode):
        """ Recursive helper that prints the subtree rooted at node (without a newline). """
        raise NotImplementedError("TODO: implement this method")


if __name__ == "__main__":
    tree = ExprTree()
    tree.initialize_simple_example() # 1 + 2
    tree.print_expression()
    print(tree.compute())

    tree.initialize_complex_example() # (1 + 2) x (5 - 3)
    tree.print_expression()
    print(tree.compute())

    tree = ExprTree("((7.5 / 2.5) - (-4 x 2))")
    tree.print_expression()
    print(tree.compute())
