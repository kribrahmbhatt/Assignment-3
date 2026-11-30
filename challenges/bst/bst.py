class IntTreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class IntBinarySearchTree:
    """
    A binary search tree (BST) of integers.

    Conventions used throughout this challenge:
    - Duplicates go LEFT: every value in a node's left subtree is <= the node's value,
      and every value in its right subtree is > the node's value.
    - Height counts NODES, not edges: an empty tree has height 0 and a single node has
      height 1. (Note: the textbook counts edges, so its heights are one less.)
    - The tree is not balanced; inserting sorted values produces a long chain.

    Every public method uses a recursive helper method (named _<method>_rec) that
    takes the current node as a parameter. See insert for an example.
    """

    def __init__(self):
        self._root = None

    def insert(self, value : int):
        """
        insert a value into the BST

        :param value: the integer value to insert
        """
        if self._root is None:
            self._root = IntTreeNode(value)
        else:
            self._insert_rec(self._root, value)

    def _insert_rec(self, node : IntTreeNode, value : int):
        """
        recursive helper method to insert a value into the BST

        :param node: the current node in the BST
        :param value: the integer value to insert
        """
        if value <= node.value:
            if node.left is None:
                # base case 1
                node.left = IntTreeNode(value)
            else:
                # recursive case 1
                self._insert_rec(node.left, value)
        else:
            if node.right is None:
                # base case 2
                node.right = IntTreeNode(value)
            else:
                # recursive case 2
                self._insert_rec(node.right, value)

    def print_in_order(self):
        """
        print the values in the BST in sorted order, on one line, separated by spaces,
        followed by a newline. An empty tree prints just the newline.
        Example: a tree containing 5, 3, 7, 2 and 4 prints "2 3 4 5 7"
        (a trailing space before the newline is fine).

        Hint: let the helper print the values, then end the line.
        print(value, end=' ') prints a value followed by a space instead of a newline.
        """
        raise NotImplementedError("TODO: implement this method")

    def _print_in_order_rec(self, node : IntTreeNode):
        """
        recursive helper method to print the values in the BST in sorted order

        :param node: the current node in the BST (may be None)

        Hint: an in-order traversal visits the left subtree, then the node itself,
        then the right subtree. Because of the BST property, that's sorted order.
        What should happen when node is None?
        """
        raise NotImplementedError("TODO: implement this method")

    def search(self, value : int) -> bool:
        """
        search the BST for a value

        :param value: the integer value to search for
        :return: True if the value is in the BST, False otherwise

        Hint: you only need to visit one path from the root down. Use the BST
        property to decide whether to continue left or right at each node.
        """
        raise NotImplementedError("TODO: implement this method")

    def _search_rec(self, node : IntTreeNode, value : int) -> bool:
        """
        recursive helper method to search for a value

        :param node: the current node in the BST (may be None)
        :param value: the integer value to search for
        :return: True if the value is in the subtree rooted at node, False otherwise

        Hint: there are two base cases (an empty subtree, and finding the value)
        and two recursive cases (go left or go right).
        """
        raise NotImplementedError("TODO: implement this method")

    def delete(self, value : int):
        """
        delete ONE occurrence of a value from the BST
        If the value is not in the BST, the tree is left unchanged (no error is raised).

        :param value: the integer value to delete

        Hint: the helper returns the (possibly new) root of the subtree it was given,
        so the caller can reconnect it, e.g. node.left = self._delete_rec(node.left, value).
        This also handles deleting the root: self._root = self._delete_rec(self._root, value).
        """
        raise NotImplementedError("TODO: implement this method")

    def _delete_rec(self, node : IntTreeNode, value : int) -> IntTreeNode:
        """
        recursive helper method to delete one occurrence of a value

        :param node: the current node in the BST (may be None)
        :param value: the integer value to delete
        :return: the root of the subtree after the deletion

        When you find the node to delete, there are three cases:
        1. no children: the subtree becomes empty (return None)
        2. one child: that child takes the node's place (return the child)
        3. two children: replace the node's value with its IN-ORDER PREDECESSOR,
           the largest value in its left subtree (go left once, then right as far as
           possible; see _max_rec). Then delete that predecessor from the left subtree.

        Hint: why the predecessor and not the successor (the smallest value in the right
        subtree)? Because duplicates go left. If the successor value appeared twice, the
        second copy would be left in the right subtree, where values must be strictly
        greater than the node's value. Copies of the predecessor are always in the left
        subtree, which allows equal values.
        """
        raise NotImplementedError("TODO: implement this method")

    def _max_rec(self, node : IntTreeNode) -> int:
        """
        recursive helper method to find the largest value in a non-empty subtree

        :param node: the root of a non-empty subtree
        :return: the largest value in the subtree

        Hint: the largest value is the rightmost node (keep going right until there
        is no right child).
        """
        raise NotImplementedError("TODO: implement this method")

    def height(self) -> int:
        """
        calculate the height of the BST, counting NODES on the longest path from the
        root down to a leaf. An empty tree has height 0 and a single node has height 1.

        :return: the height of the BST
        """
        raise NotImplementedError("TODO: implement this method")

    def _height_rec(self, node : IntTreeNode) -> int:
        """
        recursive helper method to calculate the height of a subtree

        :param node: the current node in the BST (may be None)
        :return: the height of the subtree rooted at node (0 if node is None)

        Hint: the height of a node is 1 (for the node itself) plus the larger of
        its two subtrees' heights.
        """
        raise NotImplementedError("TODO: implement this method")

    def is_bst(self) -> bool:
        """
        check whether the tree satisfies the BST property (with duplicates going left):
        every value in a node's left subtree is <= the node's value, and every value
        in its right subtree is > the node's value.
        An empty tree is a valid BST.

        :return: True if the tree is a valid BST, False otherwise

        Hint: it is NOT enough to compare each node with its two children. For example,
        this tree fails the BST property even though every parent/child pair looks fine:
                5
               /
              3
               \\
                7      (7 is in 5's left subtree, but 7 > 5)
        Instead, pass down the range of values each subtree is allowed to contain.
        """
        raise NotImplementedError("TODO: implement this method")

    def _is_bst_rec(self, node : IntTreeNode, low, high) -> bool:
        """
        recursive helper method to check the BST property

        :param node: the current node in the BST (may be None)
        :param low: every value in this subtree must be > low (None means no lower limit)
        :param high: every value in this subtree must be <= high (None means no upper limit)
        :return: True if the subtree rooted at node is a valid BST within the limits

        Hint: going left, the node's value becomes the new upper limit (high).
        Going right, it becomes the new lower limit (low).
        """
        raise NotImplementedError("TODO: implement this method")

    def mirror(self):
        """
        mirror the tree in place: swap the left and right children of every node.
        The mirrored tree is no longer a BST (its in-order traversal is in descending order).
        """
        raise NotImplementedError("TODO: implement this method")

    def _mirror_rec(self, node : IntTreeNode):
        """
        recursive helper method to mirror a subtree in place

        :param node: the current node in the BST (may be None)
        """
        raise NotImplementedError("TODO: implement this method")
