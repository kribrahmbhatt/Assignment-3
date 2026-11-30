import unittest
from datastructures.str_hashmap.chained_str_hashmap import ChainedStrHashMap

# With the default hash (first character's code) and size 10:
# "apple"/"avocado" (a = 97) and "kiwi" (k = 107) -> bucket 7, "banana" -> 8,
# "date" -> 0, "Apple" (A = 65) -> 5


def buckets(hash_map):
    """Returns the table as a Python list, e.g. [None, [('apple', 'red')], None]."""
    return [hash_map._array[i] for i in range(len(hash_map._array))]


def build(pairs, **kwargs):
    """Builds a map by putting (key, value) pairs in order."""
    hash_map = ChainedStrHashMap(**kwargs)
    for key, value in pairs:
        hash_map.put(key, value)
    return hash_map


class TestGiven(unittest.TestCase):
    """The constructor, __len__ and __str__ are given."""

    def test_new_map_is_empty(self):
        """Given: A new map has 10 empty buckets and length 0"""
        hash_map = ChainedStrHashMap()
        self.assertEqual(len(hash_map), 0)
        self.assertEqual(buckets(hash_map), [None] * 10)

    def test_custom_size(self):
        """Given: The size parameter sets the number of buckets"""
        self.assertEqual(buckets(ChainedStrHashMap(size=3)), [None] * 3)

    def test_str(self):
        """Given: str shows every bucket"""
        self.assertEqual(str(ChainedStrHashMap(size=3)), "[None, None, None]")

    def test_keys_table_order(self):
        """Given: keys lists the keys bucket by bucket, in each bucket's order"""
        hash_map = ChainedStrHashMap(size=3)
        hash_map._array[0] = [("pear", 1), ("fig", 2)]  # placed by hand, so this only tests keys
        hash_map._array[2] = [("apple", 3)]
        hash_map._n = 3
        self.assertEqual(hash_map.keys(), ["pear", "fig", "apple"])
        self.assertEqual(ChainedStrHashMap().keys(), [])


class TestSlot(unittest.TestCase):

    def test_slot(self):
        """Typical: The bucket is the first character's code compressed to the table size"""
        hash_map = ChainedStrHashMap()
        self.assertEqual(hash_map._slot("apple"), 7)
        self.assertEqual(hash_map._slot("kiwi"), 7)
        self.assertEqual(hash_map._slot("date"), 0)

    def test_slot_case_sensitive(self):
        """Edge case: Uppercase letters have different codes"""
        self.assertEqual(ChainedStrHashMap()._slot("Apple"), 5)

    def test_slot_custom_hash(self):
        """Typical: The bucket uses the hash_function parameter"""
        self.assertEqual(ChainedStrHashMap(size=7, hash_function=len)._slot("avocado"), 0)

    def test_slot_empty_key(self):
        """Error case: The empty string is not a valid key"""
        with self.assertRaises(ValueError):
            ChainedStrHashMap()._slot("")


class TestPut(unittest.TestCase):

    def test_put_single(self):
        """Typical: An entry is stored as a (key, value) tuple in a new list"""
        hash_map = build([("apple", "red")])
        self.assertEqual(len(hash_map), 1)
        self.assertEqual(buckets(hash_map)[7], [("apple", "red")])

    def test_put_collisions(self):
        """Typical: Colliding keys share a bucket, in the order they were added"""
        hash_map = build([("apple", 1), ("banana", 2), ("avocado", 3), ("kiwi", 4)])
        self.assertEqual(buckets(hash_map)[7], [("apple", 1), ("avocado", 3), ("kiwi", 4)])
        self.assertEqual(buckets(hash_map)[8], [("banana", 2)])

    def test_put_replaces_value_in_place(self):
        """Typical: Putting an existing key replaces its value at the same position"""
        hash_map = build([("apple", 1), ("avocado", 2), ("kiwi", 3), ("avocado", 20)])
        self.assertEqual(len(hash_map), 3)
        self.assertEqual(buckets(hash_map)[7], [("apple", 1), ("avocado", 20), ("kiwi", 3)])

    def test_put_any_value(self):
        """Edge case: Values can be any object, including None"""
        hash_map = build([("list", [1, 2]), ("none", None), ("number", 3.5)])
        self.assertEqual(hash_map.get("list"), [1, 2])
        self.assertIsNone(hash_map.get("none"))
        self.assertEqual(len(hash_map), 3)

    def test_put_empty_key(self):
        """Error case: Putting the empty string raises ValueError"""
        hash_map = ChainedStrHashMap()
        with self.assertRaises(ValueError):
            hash_map.put("", 1)
        self.assertEqual(len(hash_map), 0)


class TestGet(unittest.TestCase):

    def test_get_values(self):
        """Typical: get returns each key's value"""
        hash_map = build([("apple", "red"), ("banana", "yellow"), ("date", "brown")])
        self.assertEqual(hash_map.get("apple"), "red")
        self.assertEqual(hash_map.get("banana"), "yellow")
        self.assertEqual(hash_map.get("date"), "brown")

    def test_get_from_shared_bucket(self):
        """Typical: Keys in a bucket with others are found"""
        hash_map = build([("apple", 1), ("avocado", 2), ("kiwi", 3)])
        self.assertEqual(hash_map.get("kiwi"), 3)
        self.assertEqual(hash_map.get("apple"), 1)

    def test_get_missing_raises(self):
        """Error case: get raises KeyError for a missing key"""
        hash_map = build([("apple", 1)])
        with self.assertRaises(KeyError):
            hash_map.get("apricot")  # its bucket isn't empty
        with self.assertRaises(KeyError):
            hash_map.get("banana")   # its bucket is empty

    def test_get_empty_key(self):
        """Error case: get raises ValueError for the empty string"""
        with self.assertRaises(ValueError):
            ChainedStrHashMap().get("")


class TestContains(unittest.TestCase):

    def test_contains(self):
        """Typical: Keys in the map are found, others are not"""
        hash_map = build([("apple", 1), ("banana", 2), ("kiwi", 3)])
        for key in ["apple", "banana", "kiwi"]:
            self.assertTrue(hash_map.contains(key))
        for key in ["avocado", "Apple", "cherry", "app"]:
            self.assertFalse(hash_map.contains(key))

    def test_contains_empty_map(self):
        """Edge case: An empty map contains nothing"""
        self.assertFalse(ChainedStrHashMap().contains("apple"))

    def test_contains_value_none(self):
        """Edge case: A key whose value is None is still in the map"""
        self.assertTrue(build([("apple", None)]).contains("apple"))

    def test_contains_empty_key(self):
        """Error case: contains raises ValueError for the empty string"""
        with self.assertRaises(ValueError):
            ChainedStrHashMap().contains("")


class TestRemove(unittest.TestCase):

    def test_remove_from_shared_bucket(self):
        """Typical: Removing a key leaves the rest of its bucket in order"""
        hash_map = build([("apple", 1), ("avocado", 2), ("kiwi", 3)])
        hash_map.remove("avocado")
        self.assertEqual(buckets(hash_map)[7], [("apple", 1), ("kiwi", 3)])
        self.assertEqual(len(hash_map), 2)
        self.assertFalse(hash_map.contains("avocado"))

    def test_remove_last_entry_empties_bucket(self):
        """Edge case: A bucket whose last entry is removed goes back to None"""
        hash_map = build([("apple", 1), ("banana", 2)])
        hash_map.remove("banana")
        self.assertIsNone(buckets(hash_map)[8])
        self.assertEqual(len(hash_map), 1)

    def test_remove_missing_raises(self):
        """Error case: Removing a missing key raises KeyError"""
        hash_map = build([("apple", 1)])
        with self.assertRaises(KeyError):
            hash_map.remove("avocado")
        with self.assertRaises(KeyError):
            hash_map.remove("banana")
        self.assertEqual(len(hash_map), 1)

    def test_remove_twice_raises(self):
        """Error case: A key can only be removed once"""
        hash_map = build([("apple", 1)])
        hash_map.remove("apple")
        with self.assertRaises(KeyError):
            hash_map.remove("apple")

    def test_remove_empty_key(self):
        """Error case: remove raises ValueError for the empty string"""
        with self.assertRaises(ValueError):
            ChainedStrHashMap().remove("")


class TestRehash(unittest.TestCase):

    FRUITS = ["apple", "banana", "cherry", "date", "elder", "fig", "grape", "honeydew"]

    def test_no_rehash_at_load_factor_limit(self):
        """Edge case: 7 entries in 10 buckets (0.7) don't trigger a rehash"""
        hash_map = build([(fruit, i) for i, fruit in enumerate(self.FRUITS[:7])])
        self.assertEqual(len(hash_map._array), 10)

    def test_rehash_when_load_factor_exceeded(self):
        """Typical: The 8th entry (0.8 > 0.75) doubles the table, and entries move"""
        hash_map = build([(fruit, i) for i, fruit in enumerate(self.FRUITS)])
        self.assertEqual(len(hash_map._array), 20)
        self.assertEqual(len(hash_map), 8)
        self.assertEqual(buckets(hash_map)[17], [("apple", 0)])  # 97 % 20
        for i, fruit in enumerate(self.FRUITS):
            self.assertEqual(hash_map.get(fruit), i)

    def test_replacing_values_does_not_rehash(self):
        """Edge case: Replacing a value doesn't add an entry, so it never triggers a rehash"""
        hash_map = build([(fruit, 0) for fruit in self.FRUITS[:7]])
        for fruit in self.FRUITS[:7]:
            hash_map.put(fruit, 1)
        self.assertEqual(len(hash_map._array), 10)
        self.assertEqual(len(hash_map), 7)

    def test_rehash_directly(self):
        """Typical: _rehash doubles the size and splits buckets by the new size"""
        hash_map = build([("apple", 1), ("kiwi", 2), ("avocado", 3)])
        hash_map._rehash()
        self.assertEqual(len(hash_map._array), 20)
        self.assertEqual(len(hash_map), 3)
        self.assertEqual(buckets(hash_map)[17], [("apple", 1), ("avocado", 3)])  # 97 % 20
        self.assertEqual(buckets(hash_map)[7], [("kiwi", 2)])                    # 107 % 20

    def test_rehash_keeps_hash_function(self):
        """Typical: After a rehash, the same hash_function is used"""
        hash_map = build([("a", 1), ("b", 2), ("c", 3), ("d", 4)], size=4, hash_function=lambda key: 0)
        self.assertEqual(len(hash_map._array), 8)
        self.assertEqual(buckets(hash_map)[0], [("a", 1), ("b", 2), ("c", 3), ("d", 4)])

    def test_load_factor_stays_bounded(self):
        """Typical: After every put, the load factor is at most 0.75"""
        hash_map = ChainedStrHashMap(size=2)
        for i in range(50):
            hash_map.put(f"key{i}", i)
            self.assertLessEqual(len(hash_map) / len(hash_map._array), 0.75)


class TestManyOperations(unittest.TestCase):

    def test_keys_after_puts_and_removes(self):
        """Typical: keys reflects puts, replaced values and removes"""
        hash_map = build([("kiwi", 1), ("apple", 2), ("date", 3), ("apple", 4)])
        hash_map.remove("date")
        self.assertEqual(sorted(hash_map.keys()), ["apple", "kiwi"])

    def test_many_entries_same_first_letter(self):
        """Stress: 100 keys that all start with "i" (one long chain), then remove half"""
        keys = [f"item{i}" for i in range(100)]
        hash_map = build([(key, len(key)) for key in keys])
        self.assertEqual(len(hash_map), 100)
        for key in keys[::2]:
            hash_map.remove(key)
        self.assertEqual(len(hash_map), 50)
        for index, key in enumerate(keys):
            self.assertEqual(hash_map.contains(key), index % 2 == 1)
            if index % 2 == 1:
                self.assertEqual(hash_map.get(key), len(key))


if __name__ == "__main__":
    unittest.main()
