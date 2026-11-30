import ctypes


def linear_probe(i : int) -> int:
    """
    linear probing: the offset for attempt i is i, so the slots tried are
    h, h + 1, h + 2, h + 3, ... (modulo the table size)
    """
    return i


def quadratic_probe(i : int) -> int:
    """
    quadratic probing: the offset for attempt i is i squared, so the slots tried are
    h, h + 1, h + 4, h + 9, h + 16, ... (modulo the table size)
    """
    return i * i


class ProbingIntHashSet:
    """
    A set of integers stored in a hash table that uses PROBING (open addressing)
    to resolve collisions.

    Conventions used throughout this class:
    - The table is a ctypes array (self._array). Each slot holds None (empty),
      an int (a value in the set), or DELETED (a value used to be here).
    - hash_function(value) gives a hash code; the slot is the hash code
      compressed to the table size: hash_function(value) % len(self._array).
    - On a collision, attempt i (0, 1, 2, ...) tries the slot
      (hash_function(value) % size + probe(i)) % size.
      The default probe is linear_probe; quadratic_probe is the other option.
    - After an add, if the load factor (number of values / table size) is more
      than MAX_LOAD_FACTOR, the table is rehashed into one twice the size.
    """

    DELETED = "DELETED"  # marks a slot whose value was removed (a "tombstone")
    MAX_LOAD_FACTOR = 0.75

    def __init__(self, size : int = 10, hash_function = lambda x: x, probe = linear_probe):
        """
        create an empty set

        :param size: the number of slots in the table (default 10)
        :param hash_function: a function that gives a value's hash code (default: the value itself)
        :param probe: a function that gives the offset for probe attempt i (default: linear probing)
        """
        self._hash_function = hash_function
        self._probe = probe
        self._n = 0  # the number of values in the set
        self._array = self._new_array(size)

    @staticmethod
    def _new_array(size : int):
        """
        create a ctypes array of size slots, all empty (None)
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
        :return: the table's slots as a string, e.g. "[None, 11, DELETED, None]"
        """
        return "[" + ", ".join(str(self._array[i]) for i in range(len(self._array))) + "]"

    def _slot(self, value : int, attempt : int) -> int:
        """
        find the slot to try for a value on a given probe attempt

        :param value: the value being added, searched for or removed
        :param attempt: the probe attempt (0 for the first try, then 1, 2, ...)
        :return: the slot index, (hash_function(value) % size + probe(attempt)) % size

        Example: in a table of size 10 with the defaults, value 13 tries slot 3
        first (attempt 0), then slot 4 (attempt 1), then slot 5 (attempt 2).
        """
        raise NotImplementedError("TODO: implement this method")

    def contains(self, value : int) -> bool:
        """
        check whether a value is in the set

        :param value: the value to look for
        :return: True if the value is in the set, False otherwise

        Hint: try the slots for attempts 0, 1, 2, ... (at most one attempt per slot
        in the table). Finding the value means it's in the set. Finding None means
        it isn't, because add would have put it there. Keep going past DELETED:
        the value may have been added after the deleted one, further along.
        """
        raise NotImplementedError("TODO: implement this method")

    def add(self, value : int):
        """
        add a value to the set. If the value is already in the set, nothing changes.
        Afterwards, if the load factor is more than MAX_LOAD_FACTOR, rehash.

        :param value: the value to add

        Hint: probe as in contains. On the way, remember the first DELETED slot you
        pass: if the value turns out not to be in the set, it goes there (or in the
        None slot that ended the search, if there was no DELETED slot). Don't put the
        value in the first DELETED slot right away: it could already be in the set,
        further along. If every slot you tried was full (this can happen with
        quadratic_probe), call self._rehash() to make room, then add the value again.
        """
        raise NotImplementedError("TODO: implement this method")

    def remove(self, value : int):
        """
        remove a value from the set, leaving DELETED in its slot

        :param value: the value to remove
        :raises KeyError: if the value isn't in the set

        Hint: probe as in contains. Why must the slot become DELETED instead of None?
        Think about a value that was added after this one, further along the same
        probe sequence.
        """
        raise NotImplementedError("TODO: implement this method")

    def _rehash(self):
        """
        move every value into a new table twice the size. DELETED markers are not
        copied, so the new table has none.

        Hint: keep the old array, make a new one with self._new_array, reset the
        count, then add every value from the old array again. Each value's slot
        changes, because the table size is part of the slot calculation.
        """
        raise NotImplementedError("TODO: implement this method")


if __name__ == "__main__":
    numbers = ProbingIntHashSet()
    for value in [3, 13, 23, 9, 19]:
        numbers.add(value)
    print(numbers)  # 3, 13 and 23 collide; 19 wraps around to slot 0
    numbers.remove(13)
    print(numbers)
    print("contains 23:", numbers.contains(23))
