import unittest
from datastructures.str_hashmap.probing_str_hashmap import ProbingStrHashMap, linear_probe, quadratic_probe

DELETED = ProbingStrHashMap.DELETED

# With the default hash (first character's code) and size 10:
# "apple"/"avocado" (a = 97) and "kiwi" (k = 107) -> slot 7, "banana" -> 8,
# "cherry"/"coconut" -> 9, "date" -> 0, "Apple" (A = 65) -> 5


def slots(hash_map):
    """Returns the table as a Python list, e.g. [None, ('apple', 'red'), DELETED]."""
    return [hash_map._array[i] for i in range(len(hash_map._array))]


def build(pairs, **kwargs):
    """Builds a map by putting (key, value) pairs in order."""
    hash_map = ProbingStrHashMap(**kwargs)
    for key, value in pairs:
        hash_map.put(key, value)
    return hash_map


class TestGiven(unittest.TestCase):
    """The constructor, __len__ and __str__ are given."""

    def test_new_map_is_empty(self):
        """Given: A new map has 10 empty slots and length 0"""
        hash_map = ProbingStrHashMap()
        self.assertEqual(len(hash_map), 0)
        self.assertEqual(slots(hash_map), [None] * 10)

    def test_custom_size(self):
        """Given: The size parameter sets the number of slots"""
        self.assertEqual(slots(ProbingStrHashMap(size=3)), [None] * 3)

    def test_str(self):
        """Given: str shows every slot"""
        self.assertEqual(str(ProbingStrHashMap(size=3)), "[None, None, None]")

    def test_keys_table_order(self):
        """Given: keys lists the keys in table order, skipping None and DELETED"""
        hash_map = ProbingStrHashMap(size=4)
        hash_map._array[0] = ("pear", 1)  # placed by hand, so this only tests keys
        hash_map._array[1] = DELETED
        hash_map._array[3] = ("fig", 2)
        hash_map._n = 2
        self.assertEqual(hash_map.keys(), ["pear", "fig"])
        self.assertEqual(ProbingStrHashMap().keys(), [])

    def test_probe_functions(self):
        """Given: linear offsets are 0, 1, 2, 3, ...; quadratic offsets are 0, 1, 4, 9, ..."""
        self.assertEqual([linear_probe(i) for i in range(5)], [0, 1, 2, 3, 4])
        self.assertEqual([quadratic_probe(i) for i in range(5)], [0, 1, 4, 9, 16])


class TestSlot(unittest.TestCase):

    def test_slot_first_attempt(self):
        """Typical: Attempt 0 is the first character's code compressed to the table size"""
        hash_map = ProbingStrHashMap()
        self.assertEqual(hash_map._slot("apple", 0), 7)
        self.assertEqual(hash_map._slot("kiwi", 0), 7)
        self.assertEqual(hash_map._slot("date", 0), 0)

    def test_slot_case_sensitive(self):
        """Edge case: Uppercase letters have different codes"""
        self.assertEqual(ProbingStrHashMap()._slot("Apple", 0), 5)

    def test_slot_linear_probing(self):
        """Typical: Later attempts move one slot along, wrapping around"""
        hash_map = ProbingStrHashMap()
        self.assertEqual([hash_map._slot("apple", i) for i in range(4)], [7, 8, 9, 0])

    def test_slot_custom_hash_and_probe(self):
        """Typical: The slot uses the hash_function and probe parameters"""
        hash_map = ProbingStrHashMap(size=7, hash_function=len, probe=quadratic_probe)
        self.assertEqual([hash_map._slot("kiwi", i) for i in range(4)], [4, 5, 1, 6])

    def test_slot_empty_key(self):
        """Error case: The empty string is not a valid key"""
        with self.assertRaises(ValueError):
            ProbingStrHashMap()._slot("", 0)


class TestPut(unittest.TestCase):

    def test_put_single(self):
        """Typical: An entry is stored as a (key, value) tuple in its slot"""
        hash_map = build([("apple", "red")])
        self.assertEqual(len(hash_map), 1)
        self.assertEqual(slots(hash_map)[7], ("apple", "red"))

    def test_put_collisions(self):
        """Typical: Colliding keys go in the next free slots"""
        hash_map = build([("apple", 1), ("avocado", 2), ("kiwi", 3)])
        self.assertEqual(slots(hash_map)[7:10], [("apple", 1), ("avocado", 2), ("kiwi", 3)])

    def test_put_wraps_around(self):
        """Edge case: Probing past the last slot continues at slot 0"""
        hash_map = build([("cherry", 1), ("coconut", 2)])
        self.assertEqual(slots(hash_map)[9], ("cherry", 1))
        self.assertEqual(slots(hash_map)[0], ("coconut", 2))

    def test_put_replaces_value(self):
        """Typical: Putting an existing key replaces its value"""
        hash_map = build([("apple", "red"), ("apple", "green")])
        self.assertEqual(len(hash_map), 1)
        self.assertEqual(slots(hash_map)[7], ("apple", "green"))

    def test_put_replaces_value_further_along(self):
        """Typical: A key pushed along by a collision has its value replaced in place"""
        hash_map = build([("apple", 1), ("avocado", 2), ("avocado", 20)])
        self.assertEqual(len(hash_map), 2)
        self.assertEqual(slots(hash_map)[7:10], [("apple", 1), ("avocado", 20), None])

    def test_put_any_value(self):
        """Edge case: Values can be any object, including None"""
        hash_map = build([("list", [1, 2]), ("none", None), ("number", 3.5)])
        self.assertEqual(hash_map.get("list"), [1, 2])
        self.assertIsNone(hash_map.get("none"))
        self.assertEqual(len(hash_map), 3)

    def test_put_empty_key(self):
        """Error case: Putting the empty string raises ValueError"""
        hash_map = ProbingStrHashMap()
        with self.assertRaises(ValueError):
            hash_map.put("", 1)
        self.assertEqual(len(hash_map), 0)

    def test_put_custom_probe(self):
        """Typical: Quadratic probing (offsets 0, 1, 4, 9, ...) skips further ahead"""
        hash_map = build([("apple", 1), ("avocado", 2), ("kiwi", 3)], probe=quadratic_probe)
        self.assertEqual(slots(hash_map)[7], ("apple", 1))
        self.assertEqual(slots(hash_map)[8], ("avocado", 2))
        self.assertEqual(slots(hash_map)[1], ("kiwi", 3))  # (7 + 4) % 10

    def test_put_explicit_linear_probe(self):
        """Typical: Passing linear_probe gives the same layout as the default"""
        hash_map = build([("apple", 1), ("avocado", 2), ("kiwi", 3)], probe=linear_probe)
        self.assertEqual(slots(hash_map)[7:10], [("apple", 1), ("avocado", 2), ("kiwi", 3)])

    def test_put_quadratic_probe_finds_no_free_slot(self):
        """Edge case: Quadratic probing reaches only 6 of 10 slots, so put rehashes to make room"""
        pairs = [(f"key{i}", i) for i in range(7)]  # 7 keys, load factor 0.7
        linear_map = build(pairs, hash_function=lambda key: 0)
        self.assertEqual(len(linear_map._array), 10)
        quadratic_map = build(pairs, hash_function=lambda key: 0, probe=quadratic_probe)
        self.assertGreaterEqual(len(quadratic_map._array), 20)
        self.assertEqual(len(quadratic_map), 7)
        for key, value in pairs:
            self.assertEqual(quadratic_map.get(key), value)

    def test_put_reuses_deleted_slot(self):
        """Typical: A new key can go in a DELETED slot"""
        hash_map = build([("apple", 1), ("avocado", 2)])
        hash_map.remove("apple")
        hash_map.put("kiwi", 3)
        self.assertEqual(slots(hash_map)[7:9], [("kiwi", 3), ("avocado", 2)])
        self.assertEqual(len(hash_map), 2)

    def test_put_existing_key_past_deleted_slot(self):
        """Edge case: A key further along is replaced, not added again into a DELETED slot"""
        hash_map = build([("apple", 1), ("avocado", 2)])
        hash_map.remove("apple")
        hash_map.put("avocado", 20)
        self.assertEqual(slots(hash_map)[7:9], [DELETED, ("avocado", 20)])
        self.assertEqual(len(hash_map), 1)


class TestGet(unittest.TestCase):

    def test_get_values(self):
        """Typical: get returns each key's value"""
        hash_map = build([("apple", "red"), ("banana", "yellow"), ("date", "brown")])
        self.assertEqual(hash_map.get("apple"), "red")
        self.assertEqual(hash_map.get("banana"), "yellow")
        self.assertEqual(hash_map.get("date"), "brown")

    def test_get_after_collisions(self):
        """Typical: Keys pushed along by collisions are found"""
        hash_map = build([("apple", 1), ("avocado", 2), ("kiwi", 3)])
        self.assertEqual(hash_map.get("kiwi"), 3)

    def test_get_missing_raises(self):
        """Error case: get raises KeyError for a missing key"""
        hash_map = build([("apple", 1), ("avocado", 2)])
        with self.assertRaises(KeyError):
            hash_map.get("apricot")  # probes 7, 8, then stops at None
        with self.assertRaises(KeyError):
            ProbingStrHashMap().get("apple")

    def test_get_past_deleted_slot(self):
        """Typical: get keeps going past DELETED"""
        hash_map = build([("apple", 1), ("avocado", 2)])
        hash_map.remove("apple")
        self.assertEqual(hash_map.get("avocado"), 2)
        with self.assertRaises(KeyError):
            hash_map.get("apple")

    def test_get_empty_key(self):
        """Error case: get raises ValueError for the empty string"""
        with self.assertRaises(ValueError):
            ProbingStrHashMap().get("")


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
        self.assertFalse(ProbingStrHashMap().contains("apple"))

    def test_contains_value_none(self):
        """Edge case: A key whose value is None is still in the map"""
        self.assertTrue(build([("apple", None)]).contains("apple"))

    def test_contains_empty_key(self):
        """Error case: contains raises ValueError for the empty string"""
        with self.assertRaises(ValueError):
            ProbingStrHashMap().contains("")


class TestRemove(unittest.TestCase):

    def test_remove_leaves_deleted(self):
        """Typical: Removing a key leaves DELETED in its slot"""
        hash_map = build([("apple", 1), ("banana", 2)])
        hash_map.remove("apple")
        self.assertEqual(slots(hash_map)[7], DELETED)
        self.assertEqual(len(hash_map), 1)
        self.assertFalse(hash_map.contains("apple"))

    def test_remove_keeps_later_keys_findable(self):
        """Typical: Keys further along a probe sequence are still found after a remove"""
        hash_map = build([("apple", 1), ("avocado", 2), ("kiwi", 3)])
        hash_map.remove("avocado")
        self.assertEqual(hash_map.get("kiwi"), 3)
        self.assertEqual(hash_map.get("apple"), 1)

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
            ProbingStrHashMap().remove("")


class TestRehash(unittest.TestCase):

    FRUITS = ["apple", "banana", "cherry", "date", "elder", "fig", "grape", "honeydew"]

    def test_no_rehash_at_load_factor_limit(self):
        """Edge case: 7 entries in 10 slots (0.7) don't trigger a rehash"""
        hash_map = build([(fruit, i) for i, fruit in enumerate(self.FRUITS[:7])])
        self.assertEqual(len(hash_map._array), 10)

    def test_rehash_when_load_factor_exceeded(self):
        """Typical: The 8th entry (0.8 > 0.75) doubles the table, and entries move"""
        hash_map = build([(fruit, i) for i, fruit in enumerate(self.FRUITS)])
        self.assertEqual(len(hash_map._array), 20)
        self.assertEqual(len(hash_map), 8)
        self.assertEqual(slots(hash_map)[17], ("apple", 0))  # 97 % 20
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
        """Typical: _rehash doubles the size, re-places entries and drops DELETED"""
        hash_map = build([("apple", 1), ("kiwi", 2), ("banana", 3)])
        hash_map.remove("banana")
        hash_map._rehash()
        self.assertEqual(len(hash_map._array), 20)
        self.assertEqual(len(hash_map), 2)
        self.assertNotIn(DELETED, slots(hash_map))
        self.assertEqual(slots(hash_map)[17], ("apple", 1))  # 97 % 20
        self.assertEqual(slots(hash_map)[7], ("kiwi", 2))    # 107 % 20

    def test_rehash_keeps_hash_and_probe(self):
        """Typical: After a rehash, the same hash_function and probe are used"""
        hash_map = build([("a", 1), ("b", 2), ("c", 3)], size=4, hash_function=lambda key: 0,
                         probe=lambda i: 2 * i)
        self.assertEqual(len(hash_map._array), 8)
        self.assertEqual(slots(hash_map)[0:5:2], [("a", 1), ("b", 2), ("c", 3)])

    def test_load_factor_stays_bounded(self):
        """Typical: After every put, the load factor is at most 0.75"""
        hash_map = ProbingStrHashMap(size=2)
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
        """Stress: 100 keys that all start with "i" (all collide), then remove half"""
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
