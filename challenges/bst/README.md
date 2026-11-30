# Challenge: Integer Binary Search Tree

[bst.py](bst.py) contains a binary search tree (BST) of integers. `insert` is given, and shows the pattern to follow: each public method calls a **recursive helper** that takes the current node as a parameter.

## Conventions

These conventions are used by the given code and the tests:

- **Duplicates go left.** Every value in a node's left subtree is `<=` the node's value, and every value in its right subtree is `>` the node's value.
- **Height counts nodes, not edges.** An empty tree has height 0, a single node has height 1, and inserting 1, 2, 3, 4, 5 gives height 5. *The textbook counts edges, so its heights are one less.*
- The tree is not balanced.

## What to implement

Each method below has a helper (e.g. `_search_rec`), and both are described in detail in their docstrings.

- `print_in_order()`: print the values in sorted order on one line, separated by spaces, followed by a newline (e.g. `2 3 4 5 7`). An empty tree prints just the newline. Use an **in-order traversal**: left subtree, then the node, then the right subtree.
- `search(value)`: return `True` if the value is in the tree, `False` otherwise. Follow a single path down from the root.
- `delete(value)`: remove **one** occurrence of the value. If the value isn't in the tree, do nothing (don't raise an error). The helper returns the new root of the subtree it was given.
  - A node with **two children** is replaced by its **in-order predecessor**: the largest value in its left subtree (go left once, then right as far as possible, using `_max_rec`). Then delete the predecessor from the left subtree.
  - Why not the in-order successor? Because duplicates go left: if the successor value appeared twice, one copy could end up in the right subtree, which must contain only larger values.
- `height()`: the number of nodes on the longest path from the root to a leaf.
- `is_bst()`: return `True` if the tree satisfies the BST property above. **It is not enough to compare each node with its children**: a value deep in the left subtree must still be `<=` every ancestor it is to the left of. Pass the allowed range of values (`low`, `high`) down the tree.
- `mirror()`: swap the left and right children of every node. After mirroring, the tree is no longer a BST.

## Running

```
python -m unittest tests.challenges.bst.test_bst
```

The tests sometimes look inside the tree (e.g. `bst._root.left.value`) to check its structure, so follow the conventions exactly.
