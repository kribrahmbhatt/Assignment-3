import ctypes


class ChainedStrHashMap:
    """
    A map from string keys to values (any object), stored in a hash table that
    uses CHAINING (separate chaining) to resolve collisions.

    Conventions used throughout this class:
    - The table is a ctypes array (self._array). Each slot ("bucket") holds None
      (empty) or a non-empty Python list of (key, value) tuples, in the order the
      keys were added.
    - Keys are non-empty strings; every method raises ValueError for the key "".
    - hash_function(key) gives a hash code (by default, the character code of the
      key's first letter); the bucket is the hash code compressed to the table
      size: hash_function(key) % len(self._array).
    - After a put adds a new entry, if the load factor (number of entries / table
      size) is more than MAX_LOAD_FACTOR, the table is rehashed into one twice the size.
    """

    MAX_LOAD_FACTOR = 0.75

    def __init__(self, size : int = 10, hash_function = lambda key: ord(key[0])):
        """
        create an empty map

        :param size: the number of buckets in the table (default 10)
        :param hash_function: a function that gives a key's hash code (default: its first character's code)
        """
        self._hash_function = hash_function
        self._n = 0  # the number of entries in the map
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
        :return: the number of entries in the map
        """
        return self._n

    def __str__(self) -> str:
        """
        :return: the table's buckets as a string, e.g. "[None, [('apple', 'red'), ('kiwi', 'brown')]]"
        """
        return "[" + ", ".join(str(self._array[i]) for i in range(len(self._array))) + "]"

    def keys(self) -> list:
        """
        :return: a list of every key in the map, in table order (bucket 0 first, then
            each bucket's list in order), not sorted. Use sorted(my_map.keys()) for
            alphabetical order.
        """
        keys = []
        for i in range(len(self._array)):
            bucket = self._array[i]
            if bucket is not None:
                for entry in bucket:
                    keys.append(entry[0])
        return keys

    def _slot(self, key : str) -> int:
        """
        find the bucket for a key

        :param key: the key being added, searched for or removed
        :return: the bucket index, hash_function(key) % size
        :raises ValueError: if the key is the empty string

        Example: in a table of size 10 with the default hash function, "apple"
        (ord("a") is 97) and "kiwi" (ord("k") is 107) both go in bucket 7.
        """
        raise NotImplementedError("TODO: implement this method")

    def get(self, key : str):
        """
        get the value for a key

        :param key: the key to look for
        :return: the key's value
        :raises KeyError: if the key isn't in the map

        Hint: only one bucket can hold the key. An entry is a tuple, so entry[0]
        is its key and entry[1] its value.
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
        add a key and its value to the end of its bucket's list. If the key is
        already in the map, its value is replaced in place (the map's length doesn't
        change). Afterwards, if a new entry was added and the load factor is more
        than MAX_LOAD_FACTOR, rehash.

        :param key: the key (a non-empty string)
        :param value: the value (any object)
        :raises ValueError: if the key is the empty string

        Hint: an empty bucket (None) needs a new list. To replace a value, put a new
        (key, value) tuple at the same position in the list (tuples can't be changed).
        """
        raise NotImplementedError("TODO: implement this method")

    def remove(self, key : str):
        """
        remove a key and its value from the map. If its bucket becomes empty, the
        bucket goes back to None.

        :param key: the key to remove
        :raises KeyError: if the key isn't in the map
        """
        raise NotImplementedError("TODO: implement this method")

    def _rehash(self):
        """
        move every entry into a new table twice the size

        Hint: as in the int hash set, going through the old buckets in order
        (bucket 0 first) and through each bucket's list in order.
        """
        raise NotImplementedError("TODO: implement this method")


if __name__ == "__main__":
    colours = ChainedStrHashMap()
    for fruit, colour in [("apple", "red"), ("banana", "yellow"), ("avocado", "green"), ("kiwi", "brown")]:
        colours.put(fruit, colour)
    print(colours)  # "apple", "avocado" and "kiwi" all share bucket 7
    colours.put("apple", "green")
    colours.remove("banana")
    print(colours)
    print("kiwi:", colours.get("kiwi"))
