import ctypes


class ChainedIntHashSet:
    """
    A set of integers stored in a hash table that uses CHAINING (separate
    chaining) to resolve collisions.

    Conventions used throughout this class:
    - The table is a ctypes array (self._array). Each slot ("bucket") holds None
      (empty) or a non-empty Python list of the values that hash to it, in the
      order they were added.
    - hash_function(value) gives a hash code; the bucket is the hash code
      compressed to the table size: hash_function(value) % len(self._array).
    - After an add, if the load factor (number of values / table size) is more
      than MAX_LOAD_FACTOR, the table is rehashed into one twice the size.
    """

    MAX_LOAD_FACTOR = 0.75

    def __init__(self, size : int = 10, hash_function = lambda x: x):
        """
        create an empty set

        :param size: the number of buckets in the table (default 10)
        :param hash_function: a function that gives a value's hash code (default: the value itself)
        """
        self._hash_function = hash_function
        self._n = 0  # the number of values in the set
        self._array = self._new_array(size)

    @staticmethod
    def _new_array(size : int):
        """
        create a ctypes array of size buckets, all empty (None)
        (A new ctypes array's slots can't be read until they're set.)
        """
        array = (ctypes.py_object * size)()
        for i in range(size):
            array[i] = None
        return array

    def __len__(self) -> int:
        """
        :return: the number of values in the set
        """
        return self._n

    def __str__(self) -> str:
        """
        :return: the table's buckets as a string, e.g. "[None, [11, 1], None, [3]]"
        """
        return "[" + ", ".join(str(self._array[i]) for i in range(len(self._array))) + "]"

    def _slot(self, value : int) -> int:
        """
        find the bucket for a value

        :param value: the value being added, searched for or removed
        :return: the bucket index, hash_function(value) % size

        Example: in a table of size 10 with the default hash function, 3, 13 and 23
        all go in bucket 3.
        """
        raise NotImplementedError("TODO: implement this method")

    def contains(self, value : int) -> bool:
        """
        check whether a value is in the set

        :param value: the value to look for
        :return: True if the value is in the set, False otherwise

        Hint: only one bucket can hold the value. It may be None.
        """
        raise NotImplementedError("TODO: implement this method")

    def add(self, value : int):
        """
        add a value to the end of its bucket's list. If the value is already in the
        set, nothing changes. Afterwards, if the load factor is more than
        MAX_LOAD_FACTOR, rehash.

        :param value: the value to add

        Hint: an empty bucket (None) needs a new list.
        """
        raise NotImplementedError("TODO: implement this method")

    def remove(self, value : int):
        """
        remove a value from the set. If its bucket becomes empty, the bucket goes
        back to None.

        :param value: the value to remove
        :raises KeyError: if the value isn't in the set
        """
        raise NotImplementedError("TODO: implement this method")

    def _rehash(self):
        """
        move every value into a new table twice the size

        Hint: keep the old array, make a new one with self._new_array, reset the
        count, then add every value again, going through the old buckets in order
        (bucket 0 first) and through each bucket's list in order. Each value's bucket
        can change, because the table size is part of the bucket calculation.
        """
        raise NotImplementedError("TODO: implement this method")


if __name__ == "__main__":
    numbers = ChainedIntHashSet()
    for value in [3, 13, 23, 9, 19]:
        numbers.add(value)
    print(numbers)  # 3, 13 and 23 share bucket 3; 9 and 19 share bucket 9
    numbers.remove(13)
    print(numbers)
    print("contains 23:", numbers.contains(23))
