import ctypes

from ..exceptions import Empty


class IntPriorityQueue:
    """
    A min-oriented priority queue, stored as a binary heap in an array.
    Each item is a (priority, value) tuple, where the priority is an int. The item
    with the SMALLEST priority comes out first.

    Example: planning what to study for an exam. Each topic (the value) gets a
    priority, and priority 1 is studied before priority 2:
        study_list.add(2, "hash maps")
        study_list.add(1, "recursion")
        study_list.remove_min()  # (1, "recursion")

    Conventions used throughout this class:
    - The heap is a ctypes array (self._array). Index 0 is NOT used (it stays None),
      so the root is at index 1 and the items are at indexes 1 to len(self).
      Every slot after the last item is None.
    - For the item at index i: its left child is at 2 * i, its right child at
      2 * i + 1, and its parent at i // 2.
    - Heap property: every item's priority is <= its children's priorities, so the
      smallest priority is at the root. Items with equal priorities can come out in
      any order.
    - The array holds up to size items. When it's full, add doubles the size first.
    """

    def __init__(self, size : int = 10):
        """
        create an empty priority queue

        :param size: the number of items the array can hold before it needs to grow (default 10)
        """
        self._n = 0  # the number of items in the priority queue
        self._array = self._new_array(size + 1)  # + 1 because index 0 isn't used

    @staticmethod
    def _new_array(length : int):
        """
        create a ctypes array of length slots, all empty (None)
        (A new ctypes array's slots can't be read until they're set.)
        """
        array = (ctypes.py_object * length)()
        for i in range(length):
            array[i] = None
        return array

    def __len__(self) -> int:
        """
        :return: the number of items in the priority queue
        """
        return self._n

    def __str__(self) -> str:
        """
        :return: the array's slots as a string, including the unused index 0,
            e.g. "[None, (1, 'recursion'), (2, 'hash maps'), None]"
        """
        return "[" + ", ".join(str(self._array[i]) for i in range(len(self._array))) + "]"

    def is_empty(self) -> bool:
        """
        :return: True if the priority queue has no items, False otherwise
        """
        raise NotImplementedError("TODO: implement this method")

    def _parent(self, i : int) -> int:
        """
        :return: the index of the parent of the item at index i
        """
        raise NotImplementedError("TODO: implement this method")

    def _left(self, i : int) -> int:
        """
        :return: the index of the left child of the item at index i
        """
        raise NotImplementedError("TODO: implement this method")

    def _right(self, i : int) -> int:
        """
        :return: the index of the right child of the item at index i
        """
        raise NotImplementedError("TODO: implement this method")

    def _swap(self, i : int, j : int):
        """
        swap the items at indexes i and j
        """
        raise NotImplementedError("TODO: implement this method")

    def _swim(self, i : int):
        """
        swim: move the item at index i up the heap until its parent's priority is not larger

        :param i: the index of the item to move up

        Hint: this is recursive. Base case: the item is at the root (index 1), or its
        parent's priority is <= its priority. Recursive case: swap it with its parent,
        then continue from the parent's index. Compare priorities only: item[0].
        """
        raise NotImplementedError("TODO: implement this method")

    def _sink(self, i : int):
        """
        sink: move the item at index i down the heap until no child has a smaller priority

        :param i: the index of the item to move down

        Hint: this is recursive. If the item has no children (its left child's index
        is more than len(self)), stop. Otherwise find the child with the smaller
        priority (there may be no right child). If that child's priority is smaller
        than the item's, swap them and continue from the child's index.
        """
        raise NotImplementedError("TODO: implement this method")

    def _resize(self):
        """
        move the items into a new array that holds twice as many items

        Hint: with size items, the array has size + 1 slots, so the new array needs
        2 * size + 1. The items keep their indexes.
        """
        raise NotImplementedError("TODO: implement this method")

    def add(self, priority : int, value):
        """
        add an item to the priority queue

        :param priority: the item's priority (smaller comes out first)
        :param value: the item's value (any object)

        Hint: if the array is full, resize it first. Put the new item in the first
        free slot (after the last item), then swim it up.
        """
        raise NotImplementedError("TODO: implement this method")

    def min(self) -> tuple:
        """
        get the item with the smallest priority, without removing it

        :return: the (priority, value) tuple with the smallest priority
        :raises Empty: if the priority queue is empty
        """
        raise NotImplementedError("TODO: implement this method")

    def remove_min(self) -> tuple:
        """
        remove and return the item with the smallest priority

        :return: the (priority, value) tuple with the smallest priority
        :raises Empty: if the priority queue is empty

        Hint: the smallest item is at the root. Move the last item to the root,
        set the last item's old slot to None, and then sink the new root.
        """
        raise NotImplementedError("TODO: implement this method")


if __name__ == "__main__":
    study_list = IntPriorityQueue()
    for priority, topic in [(3, "sorting"), (1, "recursion"), (4, "graphs"), (2, "hash maps"), (1, "trees")]:
        study_list.add(priority, topic)
    print(study_list)
    while not study_list.is_empty():
        priority, topic = study_list.remove_min()
        print(f"{priority}: {topic}")
