import unittest
from io import StringIO
from contextlib import redirect_stdout
from challenges.bst.bst import IntBinarySearchTree, IntTreeNode


def printed(bst):
    """Returns everything bst.print_in_order() prints, unchanged."""
    captured = StringIO()
    with redirect_stdout(captured):
        bst.print_in_order()
    return captured.getvalue()


def in_order(bst):
    """Returns the tree's values in order as a space-separated string.

    Reads the nodes directly instead of calling print_in_order, so tests of other
    methods (delete, mirror) don't depend on the student's print_in_order.
    """
    values = []

    def visit(node):
        if node is not None:
            visit(node.left)
            values.append(str(node.value))
            visit(node.right)

    visit(bst._root)
    return " ".join(values)


def build(values):
    """Builds a BST by inserting values in order."""
    bst = IntBinarySearchTree()
    for val in values:
        bst.insert(val)
    return bst

class TestIntBinarySearchTree(unittest.TestCase):
    
    # Tests for insert method
    def test_insert_single_value(self):
        """Typical: Insert single value into empty tree"""
        bst = IntBinarySearchTree()
        bst.insert(5)
        self.assertEqual(bst._root.value, 5)
    
    def test_insert_multiple_values(self):
        """Typical: Insert multiple values in order"""
        bst = IntBinarySearchTree()
        bst.insert(5)
        bst.insert(3)
        bst.insert(7)
        self.assertEqual(bst._root.value, 5)
        self.assertEqual(bst._root.left.value, 3)
        self.assertEqual(bst._root.right.value, 7)
    
    def test_insert_duplicate_value(self):
        """Edge case: Insert duplicate value (goes left)"""
        bst = IntBinarySearchTree()
        bst.insert(5)
        bst.insert(5)
        self.assertEqual(bst._root.value, 5)
        self.assertEqual(bst._root.left.value, 5)

    def test_insert_triplicate_value(self):
        """Edge case: Insert triplicate value (goes left)"""
        bst = IntBinarySearchTree()
        bst.insert(5)
        bst.insert(5)
        bst.insert(5)
        self.assertEqual(bst._root.value, 5)
        self.assertEqual(bst._root.left.value, 5)
        self.assertEqual(bst._root.left.left.value, 5)
    
    def test_insert_negative_values(self):
        """Edge case: Insert negative values"""
        bst = IntBinarySearchTree()
        bst.insert(0)
        bst.insert(-5)
        bst.insert(5)
        self.assertEqual(bst._root.left.value, -5)
        self.assertEqual(bst._root.right.value, 5)
    
    def test_insert_large_dataset(self):
        """Error case: Insert many values (stress test)"""
        bst = IntBinarySearchTree()
        for i in [50, 25, 75, 10, 30, 60, 80]:
            bst.insert(i)
        self.assertIsNotNone(bst._root)
    
    # Tests for print_in_order method
    def test_print_in_order_single(self):
        """Typical: Print single value"""
        bst = IntBinarySearchTree()
        bst.insert(5)
        self.assertEqual(printed(bst).strip(), "5")

    def test_print_in_order_multiple(self):
        """Typical: Print multiple values in order"""
        bst = IntBinarySearchTree()
        for val in [5, 3, 7, 2, 4]:
            bst.insert(val)
        self.assertEqual(printed(bst).strip(), "2 3 4 5 7")

    def test_print_in_order_empty(self):
        """Edge case: Print empty tree"""
        bst = IntBinarySearchTree()
        self.assertEqual(printed(bst).strip(), "")

    def test_print_in_order_unbalanced(self):
        """Edge case: Print unbalanced tree"""
        bst = IntBinarySearchTree()
        for val in [1, 2, 3, 4, 5]:
            bst.insert(val)
        self.assertEqual(printed(bst).strip(), "1 2 3 4 5")

    def test_print_in_order_duplicates_and_negatives(self):
        """Edge case: Duplicates and negative values are printed in order"""
        bst = build([0, -5, 8, 3, -5, 8, -1, 3])
        self.assertEqual(printed(bst).strip(), "-5 -5 -1 0 3 3 8 8")

    def test_print_in_order_deep_mixed_tree(self):
        """Typical: A deeper tree with left and right branches at several levels"""
        bst = build([50, 25, 75, 10, 30, 60, 80, 27, 35, 65])
        self.assertEqual(printed(bst).strip(), "10 25 27 30 35 50 60 65 75 80")

    def test_print_in_order_ends_with_newline(self):
        """Format: The output ends with a newline (for an empty tree too)"""
        self.assertTrue(printed(build([2, 1, 3])).endswith("\n"))
        self.assertTrue(printed(IntBinarySearchTree()).endswith("\n"))

    # Tests for search method
    def test_search_existing_value(self):
        """Typical: Search for existing value"""
        bst = IntBinarySearchTree()
        for val in [5, 3, 7, 2, 4]:
            bst.insert(val)
        self.assertTrue(bst.search(3))
    
    def test_search_root_value(self):
        """Typical: Search for root value"""
        bst = IntBinarySearchTree()
        bst.insert(5)
        self.assertTrue(bst.search(5))
    
    def test_search_nonexistent_value(self):
        """Typical: Search for non-existent value"""
        bst = IntBinarySearchTree()
        for val in [5, 3, 7, 2, 4, 37, 42, 99, 101, 0]:
            bst.insert(val)
        self.assertFalse(bst.search(10))
    
    def test_search_empty_tree(self):
        """Edge case: Search in empty tree"""
        bst = IntBinarySearchTree()
        self.assertFalse(bst.search(5))
    
    def test_search_duplicate_value(self):
        """Edge case: Search for duplicate value"""
        bst = IntBinarySearchTree()
        bst.insert(5)
        bst.insert(5)
        self.assertTrue(bst.search(5))
    
    # Tests for delete method
    def test_delete_leaf_node(self):
        """Typical: Delete leaf node"""
        bst = IntBinarySearchTree()
        for val in [5, 3, 7]:
            bst.insert(val)
        bst.delete(3)
        self.assertFalse(bst.search(3))
    
    def test_delete_node_with_one_child(self):
        """Typical: Delete node with one child"""
        bst = IntBinarySearchTree()
        for val in [5, 3, 2]:
            bst.insert(val)
        bst.delete(3)
        self.assertFalse(bst.search(3))
        self.assertTrue(bst.search(2))
    
    def test_delete_node_with_two_children(self):
        """Typical: Delete node with two children"""
        bst = IntBinarySearchTree()
        for val in [5, 3, 7, 2, 4]:
            bst.insert(val)
        bst.delete(3)
        self.assertFalse(bst.search(3))
        self.assertTrue(bst.search(2))
        self.assertTrue(bst.search(4))
    
    def test_delete_nonexistent_value(self):
        """Edge case: Delete non-existent value"""
        bst = IntBinarySearchTree()
        bst.insert(5)
        bst.delete(10)
        self.assertTrue(bst.search(5))
    
    def test_delete_root_node(self):
        """Edge case: Delete root node"""
        bst = IntBinarySearchTree()
        for val in [5, 3, 7]:
            bst.insert(val)
        bst.delete(5)
        self.assertFalse(bst.search(5))


    # Tests for height method
    def test_height_empty_tree(self):
        """Edge case: Height of empty tree"""
        bst = IntBinarySearchTree()
        self.assertEqual(bst.height(), 0)

    def test_height_single_node(self):
        """Typical: Height of single node"""
        bst = IntBinarySearchTree()
        bst.insert(5)
        self.assertEqual(bst.height(), 1)

    def test_height_balanced_tree(self):
        """Typical: Height of balanced tree"""
        bst = IntBinarySearchTree()
        for val in [5, 3, 7, 2, 4, 6, 8]:
            bst.insert(val)
        self.assertEqual(bst.height(), 3)

    def test_height_unbalanced_tree(self):
        """Edge case: Height of unbalanced tree"""
        bst = IntBinarySearchTree()
        for val in [1, 2, 3, 4, 5]:
            bst.insert(val)
        self.assertEqual(bst.height(), 5)


    # Tests for is_bst method
    def test_is_bst_valid(self):
        """Typical: Valid BST"""
        bst = IntBinarySearchTree()
        for val in [5, 3, 7, 2, 4]:
            bst.insert(val)
        self.assertTrue(bst.is_bst())
    
    def test_is_bst_single_node(self):
        """Typical: Single node is valid BST"""
        bst = IntBinarySearchTree()
        bst.insert(5)
        self.assertTrue(bst.is_bst())
    
    def test_is_bst_empty(self):
        """Typical: Empty tree is valid BST"""
        bst = IntBinarySearchTree()
        self.assertTrue(bst.is_bst())
    
    def test_is_bst_invalid_left_subtree(self):
        """Edge case: Invalid left subtree"""
        bst = IntBinarySearchTree()
        bst.insert(5)
        bst.insert(3)
        bst._root.left.value = 7
        self.assertFalse(bst.is_bst())
    
    def test_is_bst_unbalanced(self):
        """Edge case: Unbalanced but valid BST"""
        bst = IntBinarySearchTree()
        for val in [1, 2, 3, 4, 5]:
            bst.insert(val)
        self.assertTrue(bst.is_bst())
    
    # Tests for mirror method
    def test_mirror_balanced_tree(self):
        """Typical: Mirror a balanced tree"""
        bst = IntBinarySearchTree()
        for val in [5, 3, 7, 2, 4]:
            bst.insert(val)
        
        self.assertEqual(bst._root.value, 5)
        self.assertEqual(bst._root.right.value, 7)
        self.assertEqual(bst._root.left.value, 3)
        self.assertEqual(bst._root.left.left.value, 2)
        self.assertEqual(bst._root.left.right.value, 4)
        bst.mirror()
        self.assertEqual(bst._root.value, 5)
        self.assertEqual(bst._root.left.value, 7)
        self.assertEqual(bst._root.right.value, 3)
        self.assertEqual(bst._root.right.right.value, 2)
        self.assertEqual(bst._root.right.left.value, 4)
    
    def test_mirror_single_node(self):
        """Typical: Mirror single node"""
        bst = IntBinarySearchTree()
        bst.insert(5)
        self.assertEqual(bst._root.value, 5)
        bst.mirror()
        self.assertEqual(bst._root.value, 5)
    
    def test_mirror_empty_tree(self):
        """Typical: Mirror empty tree"""
        bst = IntBinarySearchTree()
        bst.mirror()
        self.assertIsNone(bst._root)
    
    def test_mirror_twice_restores_tree(self):
        """Edge case: Mirroring twice restores original"""
        bst = IntBinarySearchTree()
        for val in [5, 3, 7, 2, 4, 6, 8]:
            bst.insert(val)
        bst.mirror()
        bst.mirror()
        self.assertEqual(in_order(bst), "2 3 4 5 6 7 8")
    
    def test_mirror_unbalanced_tree(self):
        """Edge case: Mirror unbalanced tree"""
        bst = IntBinarySearchTree()
        for val in [1, 2, 3, 4, 5]:
            bst.insert(val)
        self.assertEqual(bst._root.value, 1)
        self.assertEqual(bst._root.right.value, 2)
        self.assertEqual(bst._root.right.right.value, 3)
        self.assertEqual(bst._root.right.right.right.value, 4)
        self.assertEqual(bst._root.right.right.right.right.value, 5)
        self.assertIsNone(bst._root.left)
        bst.mirror()
        self.assertEqual(bst._root.value, 1)
        self.assertEqual(bst._root.left.value, 2)
        self.assertEqual(bst._root.left.left.value, 3)
        self.assertEqual(bst._root.left.left.left.value, 4)
        self.assertEqual(bst._root.left.left.left.left.value, 5)
        self.assertIsNone(bst._root.right)

    # Additional delete tests
    def test_delete_one_of_two_duplicates(self):
        """Edge case: deleting a duplicated value removes only one copy"""
        bst = build([5, 3, 5, 7])
        bst.delete(5)
        self.assertTrue(bst.search(5))
        self.assertEqual(in_order(bst), "3 5 7")
        self.assertTrue(bst.is_bst())

    def test_delete_all_duplicates(self):
        """Edge case: deleting a value as many times as it was inserted removes it"""
        bst = build([5, 5, 5])
        bst.delete(5)
        bst.delete(5)
        bst.delete(5)
        self.assertFalse(bst.search(5))
        self.assertIsNone(bst._root)

    def test_delete_root_with_two_children(self):
        """Typical: delete the root when it has two children"""
        bst = build([50, 25, 75, 10, 30, 60, 80])
        bst.delete(50)
        self.assertFalse(bst.search(50))
        self.assertEqual(in_order(bst), "10 25 30 60 75 80")
        self.assertTrue(bst.is_bst())

    def test_delete_uses_in_order_predecessor(self):
        """Typical: a node with two children is replaced by its in-order predecessor"""
        bst = build([50, 25, 75, 10, 30, 60, 80])
        bst.delete(50)
        self.assertEqual(bst._root.value, 30)
        self.assertEqual(bst._root.left.value, 25)
        self.assertIsNone(bst._root.left.right)

    def test_delete_two_children_with_duplicate_predecessor(self):
        """Edge case: the predecessor value is duplicated; the tree must stay a valid BST"""
        bst = build([10, 5, 15, 7, 7])
        bst.delete(10)
        self.assertEqual(in_order(bst), "5 7 7 15")
        self.assertTrue(bst.is_bst())

    def test_delete_empty_tree(self):
        """Edge case: deleting from an empty tree does nothing"""
        bst = IntBinarySearchTree()
        bst.delete(5)
        self.assertIsNone(bst._root)

    def test_delete_only_node(self):
        """Edge case: deleting the only node leaves an empty tree"""
        bst = build([5])
        bst.delete(5)
        self.assertIsNone(bst._root)
        self.assertEqual(bst.height(), 0)

    def test_delete_keeps_order(self):
        """Typical: after several deletes the values are still in sorted order"""
        bst = build([8, 3, 10, 1, 6, 14, 4, 7, 13])
        for val in [3, 10, 8]:
            bst.delete(val)
        self.assertEqual(in_order(bst), "1 4 6 7 13 14")
        self.assertTrue(bst.is_bst())

    def test_height_after_delete(self):
        """Typical: height shrinks when the deepest node is deleted"""
        bst = build([1, 2, 3, 4, 5])
        bst.delete(5)
        self.assertEqual(bst.height(), 4)

    # Additional search tests
    def test_search_after_many_inserts(self):
        """Typical: every inserted value is found and nearby values are not"""
        values = [50, 25, 75, 10, 30, 60, 80]
        bst = build(values)
        for val in values:
            self.assertTrue(bst.search(val))
        for val in [0, 11, 26, 55, 79, 100]:
            self.assertFalse(bst.search(val))

    # Additional height tests
    def test_height_left_chain(self):
        """Edge case: values inserted in descending order form a left chain"""
        bst = build([5, 4, 3, 2, 1])
        self.assertEqual(bst.height(), 5)

    def test_height_uneven_subtrees(self):
        """Typical: height follows the taller subtree"""
        bst = build([10, 5, 15, 12, 11])
        self.assertEqual(bst.height(), 4)

    # Additional is_bst tests
    def test_is_bst_invalid_deep_violation(self):
        """Error case: a grandchild breaks the BST property relative to the root"""
        bst = build([5, 3])
        bst._root.left.right = IntTreeNode(7)  # 7 is in 5's left subtree but 7 > 5
        self.assertFalse(bst.is_bst())

    def test_is_bst_invalid_deep_violation_right(self):
        """Error case: a grandchild in the right subtree is smaller than the root"""
        bst = build([5, 8])
        bst._root.right.left = IntTreeNode(4)  # 4 is in 5's right subtree but 4 < 5
        self.assertFalse(bst.is_bst())

    def test_is_bst_invalid_equal_on_right(self):
        """Error case: an equal value in the right subtree breaks the duplicates-left rule"""
        bst = build([5])
        bst._root.right = IntTreeNode(5)
        self.assertFalse(bst.is_bst())

    def test_is_bst_with_duplicates(self):
        """Typical: a tree with duplicates (inserted to the left) is valid"""
        bst = build([5, 5, 3, 5, 7, 7])
        self.assertTrue(bst.is_bst())

    def test_is_bst_after_mirror(self):
        """Typical: a mirrored tree is no longer a BST"""
        bst = build([5, 3, 7])
        bst.mirror()
        self.assertFalse(bst.is_bst())

    # Additional mirror tests
    def test_mirror_reverses_in_order(self):
        """Typical: in-order traversal of a mirrored tree is in descending order"""
        bst = build([5, 3, 7, 2, 4, 6, 8])
        bst.mirror()
        self.assertEqual(in_order(bst), "8 7 6 5 4 3 2")


if __name__ == '__main__':
    unittest.main()