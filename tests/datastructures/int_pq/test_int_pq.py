import unittest
from datastructures.int_pq.int_pq import IntPriorityQueue
from datastructures.exceptions import Empty

MIXED = [5, 3, 8, 1, 4, 7, 9, 2, 6]
# Adding MIXED in order gives these priorities at indexes 1 to 9 (index 0 unused):
MIXED_HEAP = [1, 2, 7, 3, 4, 8, 9, 5, 6]


def priorities(pq):
    """Returns the priorities at indexes 1 to len(pq)."""
    return [pq._array[i][0] for i in range(1, len(pq) + 1)]


def build(priority_list, **kwargs):
    """Builds a priority queue by adding (priority, "topic<priority>") in order."""
    pq = IntPriorityQueue(**kwargs)
    for priority in priority_list:
        pq.add(priority, f"topic{priority}")
    return pq


def is_heap(pq):
    """Checks the heap property: no item has a smaller priority than its parent."""
    return all(pq._array[i // 2][0] <= pq._array[i][0] for i in range(2, len(pq) + 1))


class TestGiven(unittest.TestCase):
    """The constructor, __len__ and __str__ are given."""

    def test_new_queue_is_empty(self):
        """Given: A new queue has length 0 and 11 empty slots (index 0 is unused)"""
        pq = IntPriorityQueue()
        self.assertEqual(len(pq), 0)
        self.assertEqual([pq._array[i] for i in range(len(pq._array))], [None] * 11)

    def test_custom_size(self):
        """Given: size=3 holds 3 items, so the array has 4 slots"""
        self.assertEqual(len(IntPriorityQueue(size=3)._array), 4)

    def test_str(self):
        """Given: str shows every slot, including index 0"""
        self.assertEqual(str(IntPriorityQueue(size=2)), "[None, None, None]")


class TestIndexes(unittest.TestCase):

    def test_parent(self):
        """Typical: The parent of index i is i // 2"""
        pq = IntPriorityQueue()
        self.assertEqual([pq._parent(i) for i in [2, 3, 4, 5, 7, 10]], [1, 1, 2, 2, 3, 5])

    def test_children(self):
        """Typical: The children of index i are 2i and 2i + 1"""
        pq = IntPriorityQueue()
        self.assertEqual([pq._left(i) for i in [1, 2, 3, 5]], [2, 4, 6, 10])
        self.assertEqual([pq._right(i) for i in [1, 2, 3, 5]], [3, 5, 7, 11])

    def test_swap(self):
        """Typical: _swap exchanges two items"""
        pq = build([1, 2, 3])
        pq._swap(1, 3)
        self.assertEqual(pq._array[1], (3, "topic3"))
        self.assertEqual(pq._array[3], (1, "topic1"))


class TestIsEmpty(unittest.TestCase):

    def test_is_empty(self):
        """Typical: Empty when new, not empty after an add, empty again after removing it"""
        pq = IntPriorityQueue()
        self.assertTrue(pq.is_empty())
        pq.add(1, "recursion")
        self.assertFalse(pq.is_empty())
        pq.remove_min()
        self.assertTrue(pq.is_empty())


class TestHeapHelpers(unittest.TestCase):

    def test_swim_to_root(self):
        """Typical: _swim moves a small item at the bottom all the way up"""
        pq = build([2, 4, 6, 8])
        pq._array[5] = (1, "new")  # place an item at the end by hand
        pq._n = 5
        pq._swim(5)
        self.assertEqual(priorities(pq), [1, 2, 6, 8, 4])

    def test_swim_stops(self):
        """Edge case: _swim stops when the parent's priority is not larger"""
        pq = build([2, 4, 6])
        pq._array[4] = (5, "new")
        pq._n = 4
        pq._swim(4)
        self.assertEqual(priorities(pq), [2, 4, 6, 5])

    def test_sink_to_leaf(self):
        """Typical: _sink moves a large root down, always to the smaller child"""
        pq = build([1, 2, 3, 4, 5, 6, 7])
        pq._array[1] = (9, "big")  # replace the root by hand
        pq._sink(1)
        self.assertEqual(priorities(pq), [2, 4, 3, 9, 5, 6, 7])

    def test_sink_only_left_child(self):
        """Edge case: _sink handles a node with a left child but no right child"""
        pq = build([1, 2])
        pq._array[1] = (3, "big")
        pq._sink(1)
        self.assertEqual(priorities(pq), [2, 3])

    def test_sink_ignores_slots_after_last_item(self):
        """Edge case: _sink only looks at children up to index len(pq)"""
        pq = build([1, 5, 6, 7])
        pq._array[1] = (8, "big")
        pq._array[4] = None  # simulate remove_min: 3 items left
        pq._n = 3
        pq._sink(1)
        self.assertEqual(priorities(pq), [5, 8, 6])


class TestAdd(unittest.TestCase):

    def test_add_single(self):
        """Typical: The first item goes at index 1 (the root)"""
        pq = IntPriorityQueue()
        pq.add(3, "graphs")
        self.assertEqual(len(pq), 1)
        self.assertEqual(pq._array[1], (3, "graphs"))
        self.assertIsNone(pq._array[0])

    def test_add_increasing(self):
        """Typical: Increasing priorities stay where they're added"""
        self.assertEqual(priorities(build([1, 2, 3, 4])), [1, 2, 3, 4])

    def test_add_decreasing(self):
        """Typical: Each smaller priority moves up to the root"""
        self.assertEqual(priorities(build([3, 2, 1])), [1, 3, 2])
        self.assertEqual(priorities(build([4, 3, 2, 1])), [1, 2, 3, 4])

    def test_add_mixed_layout(self):
        """Typical: The exact heap layout after adding mixed priorities"""
        self.assertEqual(priorities(build(MIXED)), MIXED_HEAP)

    def test_add_negative_and_duplicate_priorities(self):
        """Edge case: Negative and repeated priorities keep the heap property"""
        pq = build([0, -3, 5, -3, 2, 0])
        self.assertEqual(len(pq), 6)
        self.assertEqual(pq._array[1][0], -3)
        self.assertTrue(is_heap(pq))

    def test_add_keeps_value(self):
        """Typical: Values stay with their priorities, and can be any object"""
        pq = IntPriorityQueue()
        pq.add(2, ["a", "list"])
        pq.add(1, None)
        self.assertEqual(pq._array[1], (1, None))
        self.assertEqual(pq._array[2], (2, ["a", "list"]))


class TestMin(unittest.TestCase):

    def test_min(self):
        """Typical: min returns the smallest item without removing it"""
        pq = build(MIXED)
        self.assertEqual(pq.min(), (1, "topic1"))
        self.assertEqual(len(pq), 9)
        self.assertEqual(pq.min(), (1, "topic1"))

    def test_min_single(self):
        """Edge case: min of a one-item queue"""
        self.assertEqual(build([7]).min(), (7, "topic7"))

    def test_min_empty_raises(self):
        """Error case: min of an empty queue raises Empty"""
        with self.assertRaises(Empty):
            IntPriorityQueue().min()


class TestRemoveMin(unittest.TestCase):

    def test_remove_min_layout(self):
        """Typical: The last item moves to the root and down, and its old slot is cleared"""
        pq = build(MIXED)
        self.assertEqual(pq.remove_min(), (1, "topic1"))
        self.assertEqual(len(pq), 8)
        self.assertEqual(priorities(pq), [2, 3, 7, 5, 4, 8, 9, 6])
        self.assertIsNone(pq._array[9])

    def test_remove_min_sorted_order(self):
        """Typical: Removing every item gives the priorities in increasing order"""
        pq = build(MIXED)
        removed = [pq.remove_min() for _ in range(len(MIXED))]
        self.assertEqual(removed, [(p, f"topic{p}") for p in sorted(MIXED)])
        self.assertTrue(pq.is_empty())

    def test_remove_min_single(self):
        """Edge case: Removing the only item empties the queue"""
        pq = build([4])
        self.assertEqual(pq.remove_min(), (4, "topic4"))
        self.assertEqual(len(pq), 0)
        self.assertIsNone(pq._array[1])

    def test_remove_min_equal_priorities(self):
        """Edge case: Equal priorities come out together, in any order"""
        pq = IntPriorityQueue()
        for priority, topic in [(2, "trees"), (1, "recursion"), (2, "maps"), (1, "sorting")]:
            pq.add(priority, topic)
        first_two = [pq.remove_min(), pq.remove_min()]
        last_two = [pq.remove_min(), pq.remove_min()]
        self.assertEqual(sorted(first_two), [(1, "recursion"), (1, "sorting")])
        self.assertEqual(sorted(last_two), [(2, "maps"), (2, "trees")])

    def test_remove_min_empty_raises(self):
        """Error case: remove_min of an empty queue raises Empty"""
        with self.assertRaises(Empty):
            IntPriorityQueue().remove_min()
        pq = build([1])
        pq.remove_min()
        with self.assertRaises(Empty):
            pq.remove_min()

    def test_add_after_remove(self):
        """Typical: Adds and removes can be mixed"""
        pq = build([5, 1, 3])
        self.assertEqual(pq.remove_min()[0], 1)
        pq.add(2, "topic2")
        pq.add(6, "topic6")
        self.assertEqual([pq.remove_min()[0] for _ in range(4)], [2, 3, 5, 6])


class TestResize(unittest.TestCase):

    def test_no_resize_when_not_full(self):
        """Edge case: 10 items fit in the default array (11 slots)"""
        self.assertEqual(len(build(range(10))._array), 11)

    def test_resize_when_full(self):
        """Typical: The 11th item doubles the capacity to 20 (21 slots)"""
        pq = build(range(10, -1, -1))  # 10, 9, ..., 0
        self.assertEqual(len(pq._array), 21)
        self.assertEqual(len(pq), 11)
        self.assertEqual(pq.min(), (0, "topic0"))
        self.assertTrue(is_heap(pq))

    def test_resize_directly(self):
        """Typical: _resize doubles the capacity and keeps every item at its index"""
        pq = build([1, 3, 2], size=3)
        pq._resize()
        self.assertEqual(len(pq._array), 7)
        self.assertEqual(priorities(pq), [1, 3, 2])
        self.assertEqual([pq._array[i] for i in [0, 4, 5, 6]], [None] * 4)

    def test_resize_repeatedly(self):
        """Typical: A queue that starts with size 1 keeps growing"""
        pq = build([4, 2, 5, 1, 3], size=1)
        self.assertEqual(len(pq._array), 9)  # capacity 1 -> 2 -> 4 -> 8
        self.assertEqual([pq.remove_min()[0] for _ in range(5)], [1, 2, 3, 4, 5])


class TestManyOperations(unittest.TestCase):

    def test_many_items(self):
        """Stress: 200 items keep the heap property and come out sorted"""
        priority_list = [(i * 37) % 101 for i in range(200)]  # repeats some priorities
        pq = IntPriorityQueue()
        for priority in priority_list:
            pq.add(priority, "topic")
            self.assertTrue(is_heap(pq))
        removed = []
        while not pq.is_empty():
            removed.append(pq.remove_min()[0])
            self.assertTrue(is_heap(pq))
        self.assertEqual(removed, sorted(priority_list))


if __name__ == "__main__":
    unittest.main()
