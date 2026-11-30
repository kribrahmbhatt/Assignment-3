import unittest
from challenges.expr_tree.expr_tree import ExprTree, ExprTreeNode
import io
from contextlib import redirect_stdout


class TestExprTree(unittest.TestCase):
    
    # ==================== Tests for compute() ====================
    
    def test_compute_simple_addition(self):
        """Test compute with simple addition: 1 + 2"""
        tree = ExprTree()
        tree._root = ExprTreeNode('+')
        tree._root.left = ExprTreeNode('1')
        tree._root.right = ExprTreeNode('2')
        self.assertEqual(tree.compute(), 3)
    
    def test_compute_simple_addition_larger_numbers(self):
        """Test compute with simple addition: 15 + 25"""
        tree = ExprTree()
        tree._root = ExprTreeNode('+')
        tree._root.left = ExprTreeNode('15')
        tree._root.right = ExprTreeNode('25')
        self.assertEqual(tree.compute(), 40)
    
    def test_compute_complex_expression(self):
        """Test compute with complex expression: (1 + 2) x (5 - 3)"""
        tree = ExprTree()
        tree._root = ExprTreeNode('x')
        tree._root.left = ExprTreeNode('+')
        tree._root.right = ExprTreeNode('-')
        tree._root.left.left = ExprTreeNode('1')
        tree._root.left.right = ExprTreeNode('2')
        tree._root.right.left = ExprTreeNode('5')
        tree._root.right.right = ExprTreeNode('3')
        self.assertEqual(tree.compute(), 6)
    
    def test_compute_complex_expression_nested(self):
        """Test compute with deeply nested expression"""
        tree = ExprTree()
        tree._root = ExprTreeNode('+')
        tree._root.left = ExprTreeNode('x')
        tree._root.right = ExprTreeNode('2')
        tree._root.left.left = ExprTreeNode('3')
        tree._root.left.right = ExprTreeNode('4')
        self.assertEqual(tree.compute(), 14)
    
    def test_compute_single_number(self):
        """Test compute with single leaf node"""
        tree = ExprTree()
        tree._root = ExprTreeNode('5')
        self.assertEqual(tree.compute(), 5)
    
    def test_compute_single_number_zero(self):
        """Test compute with single leaf node zero"""
        tree = ExprTree()
        tree._root = ExprTreeNode('0')
        self.assertEqual(tree.compute(), 0)
    
    def test_compute_subtraction(self):
        """Test compute with subtraction"""
        tree = ExprTree()
        tree._root = ExprTreeNode('-')
        tree._root.left = ExprTreeNode('10')
        tree._root.right = ExprTreeNode('3')
        self.assertEqual(tree.compute(), 7)
    
    def test_compute_subtraction_negative_result(self):
        """Test compute with subtraction resulting in negative"""
        tree = ExprTree()
        tree._root = ExprTreeNode('-')
        tree._root.left = ExprTreeNode('5')
        tree._root.right = ExprTreeNode('10')
        self.assertEqual(tree.compute(), -5)
    
    def test_compute_division(self):
        """Test compute with division"""
        tree = ExprTree()
        tree._root = ExprTreeNode('/')
        tree._root.left = ExprTreeNode('20')
        tree._root.right = ExprTreeNode('4')
        self.assertEqual(tree.compute(), 5)
    
    def test_compute_division_float_result(self):
        """Test compute with division resulting in float"""
        tree = ExprTree()
        tree._root = ExprTreeNode('/')
        tree._root.left = ExprTreeNode('5')
        tree._root.right = ExprTreeNode('2')
        self.assertEqual(tree.compute(), 2.5)
    
    def test_compute_unknown_operator(self):
        """Test compute raises error for unknown operator"""
        tree = ExprTree()
        tree._root = ExprTreeNode('%')
        tree._root.left = ExprTreeNode('5')
        tree._root.right = ExprTreeNode('2')
        with self.assertRaises(ValueError):
            tree.compute()
    
    def test_compute_unknown_operator_ampersand(self):
        """Test compute raises error for ampersand operator"""
        tree = ExprTree()
        tree._root = ExprTreeNode('&')
        tree._root.left = ExprTreeNode('5')
        tree._root.right = ExprTreeNode('2')
        with self.assertRaises(ValueError):
            tree.compute()
    
    # ==================== Tests for print_expression() ====================
    
    def test_print_expression_simple(self):
        """Test print_expression with simple addition"""
        tree = ExprTree()
        tree._root = ExprTreeNode('+')
        tree._root.left = ExprTreeNode('1')
        tree._root.right = ExprTreeNode('2')
        
        f = io.StringIO()
        with redirect_stdout(f):
            tree.print_expression()
        self.assertEqual(f.getvalue(), "(1+2)\n")
    
    def test_print_expression_simple_subtraction(self):
        """Test print_expression with simple subtraction"""
        tree = ExprTree()
        tree._root = ExprTreeNode('-')
        tree._root.left = ExprTreeNode('8')
        tree._root.right = ExprTreeNode('3')
        
        f = io.StringIO()
        with redirect_stdout(f):
            tree.print_expression()
        self.assertEqual(f.getvalue(), "(8-3)\n")
    
    def test_print_expression_complex(self):
        """Test print_expression with complex expression"""
        tree = ExprTree()
        tree._root = ExprTreeNode('x')
        tree._root.left = ExprTreeNode('+')
        tree._root.right = ExprTreeNode('-')
        tree._root.left.left = ExprTreeNode('1')
        tree._root.left.right = ExprTreeNode('2')
        tree._root.right.left = ExprTreeNode('5')
        tree._root.right.right = ExprTreeNode('3')
        
        f = io.StringIO()
        with redirect_stdout(f):
            tree.print_expression()
        self.assertEqual(f.getvalue(), "((1+2)x(5-3))\n")
    
    def test_print_expression_complex_division(self):
        """Test print_expression with complex division expression"""
        tree = ExprTree()
        tree._root = ExprTreeNode('/')
        tree._root.left = ExprTreeNode('+')
        tree._root.right = ExprTreeNode('-')
        tree._root.left.left = ExprTreeNode('6')
        tree._root.left.right = ExprTreeNode('3')
        tree._root.right.left = ExprTreeNode('8')
        tree._root.right.right = ExprTreeNode('1')
        
        f = io.StringIO()
        with redirect_stdout(f):
            tree.print_expression()
        self.assertEqual(f.getvalue(), "((6+3)/(8-1))\n")
    
    def test_print_expression_single_number(self):
        """Test print_expression with single leaf node"""
        tree = ExprTree()
        tree._root = ExprTreeNode('7')
        
        f = io.StringIO()
        with redirect_stdout(f):
            tree.print_expression()
        self.assertEqual(f.getvalue(), "7\n")
    
    def test_print_expression_single_number_zero(self):
        """Test print_expression with single leaf node zero"""
        tree = ExprTree()
        tree._root = ExprTreeNode('0')
        
        f = io.StringIO()
        with redirect_stdout(f):
            tree.print_expression()
        self.assertEqual(f.getvalue(), "0\n")


def printed(tree):
    """Returns what tree.print_expression() prints."""
    f = io.StringIO()
    with redirect_stdout(f):
        tree.print_expression()
    return f.getvalue()


class TestExprTreeEdgeCases(unittest.TestCase):

    def test_compute_empty_tree(self):
        """Error case: computing an empty tree raises ValueError"""
        with self.assertRaises(ValueError):
            ExprTree().compute()

    def test_compute_division_by_zero(self):
        """Error case: dividing by zero raises ZeroDivisionError"""
        tree = ExprTree()
        tree._root = ExprTreeNode('/', ExprTreeNode('1'), ExprTreeNode('0'))
        with self.assertRaises(ZeroDivisionError):
            tree.compute()

    def test_compute_negative_and_decimal_leaves(self):
        """Typical: leaves can be negative numbers and decimals"""
        tree = ExprTree()
        tree._root = ExprTreeNode('x', ExprTreeNode('-2.5'), ExprTreeNode('4'))
        self.assertEqual(tree.compute(), -10.0)

    def test_compute_returns_int_for_integers(self):
        """Typical: integer leaves give an int result (except division)"""
        tree = ExprTree()
        tree.initialize_complex_example()
        result = tree.compute()
        self.assertEqual(result, 6)
        self.assertIsInstance(result, int)

    def test_compute_unknown_operator_nested(self):
        """Error case: an unknown operator deeper in the tree raises ValueError"""
        tree = ExprTree()
        tree._root = ExprTreeNode('+', ExprTreeNode('1'), ExprTreeNode('^', ExprTreeNode('2'), ExprTreeNode('3')))
        with self.assertRaises(ValueError):
            tree.compute()

    def test_print_expression_empty_tree(self):
        """Edge case: an empty tree prints just a newline"""
        self.assertEqual(printed(ExprTree()), "\n")

    def test_print_expression_negative_decimal(self):
        """Edge case: numbers are printed exactly as they are stored"""
        tree = ExprTree()
        tree._root = ExprTreeNode('-', ExprTreeNode('2.50'), ExprTreeNode('-3'))
        self.assertEqual(printed(tree), "(2.50--3)\n")

    def test_print_expression_left_deep(self):
        """Typical: a deeply nested expression on the left"""
        tree = ExprTree()
        tree._root = ExprTreeNode('/',
                                  ExprTreeNode('x', ExprTreeNode('+', ExprTreeNode('1'), ExprTreeNode('2')), ExprTreeNode('3')),
                                  ExprTreeNode('4'))
        self.assertEqual(printed(tree), "(((1+2)x3)/4)\n")


class TestExprTreeParsing(unittest.TestCase):

    def test_parse_empty_string(self):
        """Edge case: no expression gives an empty tree"""
        self.assertIsNone(ExprTree()._root)
        self.assertIsNone(ExprTree("")._root)

    def test_parse_single_number(self):
        """Typical: a bare number is a single leaf"""
        tree = ExprTree("42")
        self.assertEqual(tree._root.data, "42")
        self.assertIsNone(tree._root.left)
        self.assertIsNone(tree._root.right)

    def test_parse_simple_structure(self):
        """Typical: (1+2) becomes an operator node with two leaves"""
        tree = ExprTree("(1+2)")
        self.assertEqual(tree._root.data, "+")
        self.assertEqual(tree._root.left.data, "1")
        self.assertEqual(tree._root.right.data, "2")

    def test_parse_complex_structure(self):
        """Typical: the complex example parses to the same tree as initialize_complex_example"""
        tree = ExprTree("((1+2)x(5-3))")
        self.assertEqual(tree._root.data, "x")
        self.assertEqual(tree._root.left.data, "+")
        self.assertEqual(tree._root.right.data, "-")
        self.assertEqual(tree._root.left.left.data, "1")
        self.assertEqual(tree._root.left.right.data, "2")
        self.assertEqual(tree._root.right.left.data, "5")
        self.assertEqual(tree._root.right.right.data, "3")

    def test_parse_multi_digit_numbers(self):
        """Typical: numbers can have several digits"""
        tree = ExprTree("(150/25)")
        self.assertEqual(tree._root.left.data, "150")
        self.assertEqual(tree._root.right.data, "25")
        self.assertEqual(tree.compute(), 6)

    def test_parse_negative_numbers(self):
        """Edge case: a '-' directly before a number is a negative sign"""
        tree = ExprTree("(-3+-4)")
        self.assertEqual(tree._root.data, "+")
        self.assertEqual(tree._root.left.data, "-3")
        self.assertEqual(tree._root.right.data, "-4")
        self.assertEqual(tree.compute(), -7)

    def test_parse_minus_negative(self):
        """Edge case: (3--2) is 3 minus -2"""
        tree = ExprTree("(3--2)")
        self.assertEqual(tree._root.data, "-")
        self.assertEqual(tree._root.right.data, "-2")
        self.assertEqual(tree.compute(), 5)

    def test_parse_decimals(self):
        """Typical: numbers can be decimals"""
        tree = ExprTree("(1.5x2.25)")
        self.assertEqual(tree._root.left.data, "1.5")
        self.assertEqual(tree.compute(), 3.375)

    def test_parse_whitespace_ignored(self):
        """Edge case: whitespace anywhere is ignored"""
        tree = ExprTree("  ( ( 1 + 2 )  x ( 5 - 3 ) ) ")
        self.assertEqual(printed(tree), "((1+2)x(5-3))\n")
        self.assertEqual(tree.compute(), 6)

    def test_parse_and_compute(self):
        """Typical: parse then compute several expressions"""
        cases = {
            "7": 7,
            "-7": -7,
            "(8/2)": 4,
            "((2x3)+(4x5))": 26,
            "(((1+2)+3)+4)": 10,
            "(1+(2+(3+4)))": 10,
            "((7.5/2.5)-(-4x2))": 11,
            "((10-(2x3))/(1+1))": 2,
        }
        for expression, expected in cases.items():
            with self.subTest(expression=expression):
                self.assertEqual(ExprTree(expression).compute(), expected)

    def test_round_trip(self):
        """Typical: printing a parsed expression gives back the expression"""
        for expression in ["5", "-2.5", "(1+2)", "((1+2)x(5-3))", "(3--2)",
                           "(((1+2)x3)/4)", "(1/(2/(3/4)))", "((0.5+1)-(-6x7))"]:
            with self.subTest(expression=expression):
                self.assertEqual(printed(ExprTree(expression)), expression + "\n")

    def test_parse_malformed(self):
        """Error case: malformed expressions raise ValueError"""
        for expression in [
            "1+2",        # missing brackets
            "((1+2))",    # extra brackets
            "(5)",        # brackets around a number
            "(1+2",       # missing ')'
            "1+2)",       # missing '('
            "(1+)",       # missing right number
            "(+2)",       # missing left number
            "(12)",       # missing operator
            "(1*2)",      # * is not an operator (use x)
            "(1%2)",      # unknown operator
            "(1+2)3",     # extra characters after the expression
            "(1+2)(3+4)", # two expressions
            "abc",        # not a number
            "1.2.3",      # too many decimal points
            "-",          # a sign with no number
            "-(1+2)",     # a sign must be directly before a number
            "()",         # empty brackets
            "(",          # unexpected end
            "   ",        # only whitespace
        ]:
            with self.subTest(expression=expression):
                with self.assertRaises(ValueError):
                    ExprTree(expression)


if __name__ == "__main__":
    unittest.main()