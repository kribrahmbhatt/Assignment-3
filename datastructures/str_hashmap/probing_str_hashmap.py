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


class ProbingStrHashMap:
    """
    A map from string keys to values (any object), stored in a hash table that
    uses PROBING (open addressing) to resolve collisions.

    Conventions used throughout this class:
    - The table is a ctypes array (self._array). Each slot holds None (empty),
      a (key, value) tuple (an entry in the map), or DELETED (an entry used to be here).
    - Keys are non-empty strings; every method raises ValueError for the key "".
    - hash_function(key) gives a hash code (by default, the character code of the
      key's first letter); the slot is the hash code compressed to the table size:
      hash_function(key) % len(self._array).
    - On a collision, attempt i (0, 1, 2, ...) tries the slot
      (hash_function(key) % size + probe(i)) % size.
      The default probe is linear_probe; quadratic_probe is the other option.
    - After a put adds a new entry, if the load factor (number of entries / table
      size) is more than MAX_LOAD_FACTOR, the table is rehashed into one twice the size.
    """

    DELETED = "DELETED"  # marks a slot whose entry was removed (a "tombstone")
    MAX_LOAD_FACTOR = 0.75

    def __init__(self, size : int = 10, hash_function = lambda key: ord(key[0]), probe = linear_probe):
        """
        create an empty map

        :param size: the number of slots in the table (default 10)
        :param hash_function: a function that gives a key's hash code (default: its first character's code)
        :param probe: a function that gives the offset for probe attempt i (default: linear probing)
        """
        self._hash_function = hash_function
        self._probe = probe
        self._n = 0  # the number of entries in the map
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
        :return: the number of entries in the map
        """
        return self._n

    def __str__(self) -> str:
        """
        :return: the table's slots as a string, e.g. "[None, ('apple', 'red'), DELETED]"
        """
        return "[" + ", ".join(str(self._array[i]) for i in range(len(self._array))) + "]"

    def keys(self) -> list:
        """
        :return: a list of every key in the map, in table order (slot 0 first),
            not sorted. Use sorted(my_map.keys()) for alphabetical order.
        """
        keys = []
        for i in range(len(self._array)):
            slot = self._array[i]
            if slot is not None and slot is not self.DELETED:
                keys.append(slot[0])
        return keys

    def _slot(self, key : str, attempt : int) -> int:
        """
        find the slot to try for a key on a given probe attempt

        :param key: the key being added, searched for or removed
        :param attempt: the probe attempt (0 for the first try, then 1, 2, ...)
        :return: the slot index, (hash_function(key) % size + probe(attempt)) % size
        :raises ValueError: if the key is the empty string

        Example: in a table of size 10 with the defaults, "apple" (ord("a") is 97)
        tries slot 7 first (attempt 0), then slot 8 (attempt 1), then slot 9 (attempt 2).
        """
        raise NotImplementedError("TODO: implement this method")

    def get(self, key : str):
        """
        get the value for a key

        :param key: the key to look for
        :return: the key's value
        :raises KeyError: if the key isn't in the map

        Hint: try the slots for attempts 0, 1, 2, ... (at most one attempt per slot
        in the table), as in the int hash set. An entry is a tuple, so entry[0] is
        its key and entry[1] its value. Check for None and DELETED before looking
        inside a slot.
        """
        raise NotImplementedError("TODO: implement this method")

    def contains(self, key : str) -> bool:
        """
        check whether a key is in the map

        :param key: the key to look for
        :return: True if the key is in the map, False otherwise
        """
        raise NotImplementedError("TODO: implement this method")

    def put(self, key : str, value):
        """
        add a key and its value to the map. If the key is already in the map, its
        value is replaced (the map's length doesn't change).
        Afterwards, if a new entry was added and the load factor is more than
        MAX_LOAD_FACTOR, rehash.

        :param key: the key (a non-empty string)
        :param value: the value (any object)
        :raises ValueError: if the key is the empty string

        Hint: like add in the int hash set, remember the first DELETED slot you pass.
        If you find the key, replace its entry with a new (key, value) tuple (tuples
        can't be changed). If you reach None, the key isn't in the map. If every slot
        you tried was full (this can happen with quadratic_probe), call self._rehash()
        to make room, then put the entry again.
        """
        raise NotImplementedError("TODO: implement this method")

    def remove(self, key : str):
        """
        remove a key and its value from the map, leaving DELETED in its slot

        :param key: the key to remove
        :raises KeyError: if the key isn't in the map
        """
        raise NotImplementedError("TODO: implement this method")

    def _rehash(self):
        """
        move every entry into a new table twice the size. DELETED markers are not
        copied, so the new table has none.

        Hint: as in the int hash set, going through the old slots in order (slot 0 first).
        """
        raise NotImplementedError("TODO: implement this method")


if __name__ == "__main__":
    colours = ProbingStrHashMap()
    for fruit, colour in [("apple", "red"), ("banana", "yellow"), ("avocado", "green"), ("kiwi", "brown")]:
        colours.put(fruit, colour)
    print(colours)  # "apple", "avocado" and "kiwi" all hash to slot 7
    colours.put("apple", "green")
    colours.remove("banana")
    print(colours)
    print("kiwi:", colours.get("kiwi"))
