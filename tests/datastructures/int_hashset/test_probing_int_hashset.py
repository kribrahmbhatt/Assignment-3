import unittest
from datastructures.int_hashset.probing_int_hashset import ProbingIntHashSet, linear_probe, quadratic_probe

DELETED = ProbingIntHashSet.DELETED


def slots(hash_set):
    """Returns the table as a Python list, e.g. [None, 11, DELETED, None]."""
    return [hash_set._array[i] for i in range(len(hash_set._array))]


def build(values, **kwargs):
    """Builds a set by adding values in order."""
    hash_set = ProbingIntHashSet(**kwargs)
    for value in values:
        hash_set.add(value)
    return hash_set


class TestGiven(unittest.TestCase):
    """The constructor, __len__ and __str__ are given."""

    def test_new_set_is_empty(self):
        """Given: A new set has 10 empty slots and length 0"""
        hash_set = ProbingIntHashSet()
        self.assertEqual(len(hash_set), 0)
        self.assertEqual(slots(hash_set), [None] * 10)

    def test_custom_size(self):
        """Given: The size parameter sets the number of slots"""
        self.assertEqual(slots(ProbingIntHashSet(size=3)), [None] * 3)

    def test_str(self):
        """Given: str shows every slot"""
        self.assertEqual(str(ProbingIntHashSet(size=3)), "[None, None, None]")

    def test_probe_functions(self):
        """Given: linear offsets are 0, 1, 2, 3, ...; quadratic offsets are 0, 1, 4, 9, ..."""
        self.assertEqual([linear_probe(i) for i in range(5)], [0, 1, 2, 3, 4])
        self.assertEqual([quadratic_probe(i) for i in range(5)], [0, 1, 4, 9, 16])


class TestSlot(unittest.TestCase):

    def test_slot_first_attempt(self):
        """Typical: Attempt 0 is the hash code compressed to the table size"""
        hash_set = ProbingIntHashSet()
        self.assertEqual(hash_set._slot(13, 0), 3)
        self.assertEqual(hash_set._slot(7, 0), 7)
        self.assertEqual(hash_set._slot(40, 0), 0)

    def test_slot_linear_probing(self):
        """Typical: Later attempts move one slot along, wrapping around"""
        hash_set = ProbingIntHashSet()
        self.assertEqual([hash_set._slot(13, i) for i in range(3)], [3, 4, 5])
        self.assertEqual([hash_set._slot(8, i) for i in range(4)], [8, 9, 0, 1])

    def test_slot_negative_value(self):
        """Edge case: A negative hash code still gives a slot in range"""
        self.assertEqual(ProbingIntHashSet()._slot(-1, 0), 9)

    def test_slot_custom_hash_and_probe(self):
        """Typical: The slot uses the hash_function and probe parameters"""
        hash_set = ProbingIntHashSet(size=7, hash_function=lambda x: x * 2, probe=quadratic_probe)
        self.assertEqual([hash_set._slot(5, i) for i in range(4)], [3, 4, 0, 5])


class TestContains(unittest.TestCase):

    def test_contains_empty(self):
        """Edge case: An empty set contains nothing"""
        self.assertFalse(ProbingIntHashSet().contains(5))

    def test_contains_added_values(self):
        """Typical: Added values are found, others are not"""
        hash_set = build([4, 17, 22])
        for value in [4, 17, 22]:
            self.assertTrue(hash_set.contains(value))
        for value in [0, 7, 12, 14]:
            self.assertFalse(hash_set.contains(value))

    def test_contains_after_collisions(self):
        """Typical: Values pushed along by collisions are still found"""
        hash_set = build([3, 13, 23])
        self.assertTrue(hash_set.contains(23))
        self.assertFalse(hash_set.contains(33))  # probes 3, 4, 5, then stops at None

    def test_contains_full_cluster_wraps(self):
        """Edge case: The search wraps around the end of the table"""
        hash_set = build([9, 19, 29])
        self.assertEqual(slots(hash_set)[9], 9)
        self.assertTrue(hash_set.contains(29))
        self.assertFalse(hash_set.contains(39))


class TestAdd(unittest.TestCase):

    def test_add_single(self):
        """Typical: A value goes in the slot for its hash code"""
        hash_set = build([7])
        self.assertEqual(len(hash_set), 1)
        self.assertEqual(slots(hash_set)[7], 7)

    def test_add_collisions_linear(self):
        """Typical: Colliding values go in the next free slots"""
        hash_set = build([3, 13, 23])
        self.assertEqual(slots(hash_set)[3:6], [3, 13, 23])
        self.assertEqual(len(hash_set), 3)

    def test_add_wraps_around(self):
        """Edge case: Probing past the last slot continues at slot 0"""
        hash_set = build([9, 19])
        self.assertEqual(slots(hash_set)[9], 9)
        self.assertEqual(slots(hash_set)[0], 19)

    def test_add_duplicate(self):
        """Edge case: Adding a value that's already there changes nothing"""
        hash_set = build([3, 13, 3, 13])
        self.assertEqual(len(hash_set), 2)
        self.assertEqual(slots(hash_set), [None, None, None, 3, 13, None, None, None, None, None])

    def test_add_negative(self):
        """Edge case: Negative values are stored like any other"""
        hash_set = build([-1, -11])
        self.assertEqual(slots(hash_set)[9], -1)
        self.assertEqual(slots(hash_set)[0], -11)
        self.assertTrue(hash_set.contains(-11))

    def test_add_custom_hash(self):
        """Typical: A hash function that always gives 0 makes every value collide"""
        hash_set = build([5, 6, 7], hash_function=lambda x: 0)
        self.assertEqual(slots(hash_set)[0:3], [5, 6, 7])

    def test_add_custom_probe(self):
        """Typical: Quadratic probing (offsets 0, 1, 4, 9, ...) skips further ahead"""
        hash_set = build([3, 13, 23], probe=quadratic_probe)
        self.assertEqual(slots(hash_set)[3], 3)
        self.assertEqual(slots(hash_set)[4], 13)
        self.assertEqual(slots(hash_set)[7], 23)

    def test_add_explicit_linear_probe(self):
        """Typical: Passing linear_probe gives the same layout as the default"""
        hash_set = build([3, 13, 23], probe=linear_probe)
        self.assertEqual(slots(hash_set)[3:6], [3, 13, 23])

    def test_add_quadratic_probe_wraps(self):
        """Edge case: Quadratic offsets wrap around the table too"""
        hash_set = build([8, 18, 28, 38], probe=quadratic_probe)
        self.assertEqual([slots(hash_set)[i] for i in [8, 9, 2, 7]], [8, 18, 28, 38])

    def test_add_quadratic_probe_finds_no_free_slot(self):
        """Edge case: Quadratic probing reaches only 6 of 10 slots, so add rehashes to make room"""
        values = range(7)  # 7 values, load factor 0.7: linear probing fits them in 10 slots
        linear_set = build(values, hash_function=lambda x: 0)
        self.assertEqual(len(linear_set._array), 10)
        quadratic_set = build(values, hash_function=lambda x: 0, probe=quadratic_probe)
        self.assertGreaterEqual(len(quadratic_set._array), 20)
        self.assertEqual(len(quadratic_set), 7)
        for value in values:
            self.assertTrue(quadratic_set.contains(value))

    def test_add_reuses_deleted_slot(self):
        """Typical: A new value can go in a DELETED slot"""
        hash_set = build([3, 13])
        hash_set.remove(3)
        hash_set.add(23)
        self.assertEqual(slots(hash_set)[3:5], [23, 13])
        self.assertEqual(len(hash_set), 2)

    def test_add_existing_value_past_deleted_slot(self):
        """Edge case: A value further along isn't added again into a DELETED slot"""
        hash_set = build([3, 13])
        hash_set.remove(3)
        hash_set.add(13)
        self.assertEqual(slots(hash_set)[3:5], [DELETED, 13])
        self.assertEqual(len(hash_set), 1)


class TestRemove(unittest.TestCase):

    def test_remove_leaves_deleted(self):
        """Typical: Removing a value leaves DELETED in its slot"""
        hash_set = build([4, 7])
        hash_set.remove(4)
        self.assertEqual(slots(hash_set)[4], DELETED)
        self.assertEqual(len(hash_set), 1)
        self.assertFalse(hash_set.contains(4))
        self.assertTrue(hash_set.contains(7))

    def test_remove_keeps_later_values_findable(self):
        """Typical: Values further along a probe sequence are still found after a remove"""
        hash_set = build([3, 13, 23])
        hash_set.remove(13)
        self.assertTrue(hash_set.contains(23))
        self.assertTrue(hash_set.contains(3))
        self.assertFalse(hash_set.contains(13))

    def test_remove_missing_raises(self):
        """Error case: Removing a value that isn't there raises KeyError"""
        hash_set = build([3, 13])
        with self.assertRaises(KeyError):
            hash_set.remove(23)
        with self.assertRaises(KeyError):
            ProbingIntHashSet().remove(1)

    def test_remove_twice_raises(self):
        """Error case: A value can only be removed once"""
        hash_set = build([5])
        hash_set.remove(5)
        with self.assertRaises(KeyError):
            hash_set.remove(5)
        self.assertEqual(len(hash_set), 0)


class TestRehash(unittest.TestCase):

    def test_no_rehash_at_load_factor_limit(self):
        """Edge case: 7 values in 10 slots (0.7) don't trigger a rehash"""
        self.assertEqual(len(build(range(7))._array), 10)

    def test_rehash_when_load_factor_exceeded(self):
        """Typical: The 8th value (0.8 > 0.75) doubles the table, and values move"""
        hash_set = build([0, 1, 2, 3, 4, 5, 6, 17])
        self.assertEqual(len(hash_set._array), 20)
        self.assertEqual(len(hash_set), 8)
        self.assertEqual(slots(hash_set)[17], 17)  # was at slot 7 in the old table

    def test_rehash_directly(self):
        """Typical: _rehash doubles the size, re-places values and drops DELETED"""
        hash_set = build([5, 15, 25])
        hash_set.remove(5)
        hash_set._rehash()
        self.assertEqual(len(hash_set._array), 20)
        self.assertEqual(len(hash_set), 2)
        self.assertNotIn(DELETED, slots(hash_set))
        self.assertEqual(slots(hash_set)[15], 15)
        self.assertEqual(slots(hash_set)[5], 25)

    def test_rehash_keeps_hash_and_probe(self):
        """Typical: After a rehash, the same hash_function and probe are used"""
        hash_set = build([1, 2, 3], size=4, hash_function=lambda x: 0, probe=lambda i: 2 * i)
        self.assertEqual(len(hash_set._array), 8)
        self.assertEqual(slots(hash_set)[0:5:2], [1, 2, 3])

    def test_load_factor_stays_bounded(self):
        """Typical: After every add, the load factor is at most 0.75"""
        hash_set = ProbingIntHashSet(size=2)
        for value in range(50):
            hash_set.add(value * 7)
            self.assertLessEqual(len(hash_set) / len(hash_set._array), 0.75)


class TestManyOperations(unittest.TestCase):

    def test_many_values(self):
        """Stress: Add 200 values, remove half, and check every value"""
        values = [(v * 37) % 1000 for v in range(200)]  # 200 different values
        hash_set = build(values)
        self.assertEqual(len(hash_set), 200)
        for value in values[::2]:
            hash_set.remove(value)
        self.assertEqual(len(hash_set), 100)
        for index, value in enumerate(values):
            self.assertEqual(hash_set.contains(value), index % 2 == 1)


if __name__ == "__main__":
    unittest.main()
