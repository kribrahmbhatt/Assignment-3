import unittest
from datastructures.int_hashset.chained_int_hashset import ChainedIntHashSet


def buckets(hash_set):
    """Returns the table as a Python list, e.g. [None, [11, 1], None, [3]]."""
    return [hash_set._array[i] for i in range(len(hash_set._array))]


def build(values, **kwargs):
    """Builds a set by adding values in order."""
    hash_set = ChainedIntHashSet(**kwargs)
    for value in values:
        hash_set.add(value)
    return hash_set


class TestGiven(unittest.TestCase):
    """The constructor, __len__ and __str__ are given."""

    def test_new_set_is_empty(self):
        """Given: A new set has 10 empty buckets and length 0"""
        hash_set = ChainedIntHashSet()
        self.assertEqual(len(hash_set), 0)
        self.assertEqual(buckets(hash_set), [None] * 10)

    def test_custom_size(self):
        """Given: The size parameter sets the number of buckets"""
        self.assertEqual(buckets(ChainedIntHashSet(size=3)), [None] * 3)

    def test_str(self):
        """Given: str shows every bucket"""
        self.assertEqual(str(ChainedIntHashSet(size=3)), "[None, None, None]")


class TestSlot(unittest.TestCase):

    def test_slot(self):
        """Typical: The bucket is the hash code compressed to the table size"""
        hash_set = ChainedIntHashSet()
        self.assertEqual(hash_set._slot(13), 3)
        self.assertEqual(hash_set._slot(7), 7)
        self.assertEqual(hash_set._slot(40), 0)

    def test_slot_negative_value(self):
        """Edge case: A negative hash code still gives a bucket in range"""
        self.assertEqual(ChainedIntHashSet()._slot(-1), 9)

    def test_slot_custom_hash(self):
        """Typical: The bucket uses the hash_function parameter"""
        hash_set = ChainedIntHashSet(size=7, hash_function=lambda x: x * 2)
        self.assertEqual(hash_set._slot(5), 3)


class TestContains(unittest.TestCase):

    def test_contains_empty(self):
        """Edge case: An empty set contains nothing"""
        self.assertFalse(ChainedIntHashSet().contains(5))

    def test_contains_added_values(self):
        """Typical: Added values are found, others are not"""
        hash_set = build([4, 17, 22])
        for value in [4, 17, 22]:
            self.assertTrue(hash_set.contains(value))
        for value in [0, 7, 12, 14]:
            self.assertFalse(hash_set.contains(value))

    def test_contains_in_shared_bucket(self):
        """Typical: Values in a bucket with others are found"""
        hash_set = build([3, 13, 23])
        self.assertTrue(hash_set.contains(23))
        self.assertTrue(hash_set.contains(3))
        self.assertFalse(hash_set.contains(33))


class TestAdd(unittest.TestCase):

    def test_add_single(self):
        """Typical: A value goes in a new list in its bucket"""
        hash_set = build([7])
        self.assertEqual(len(hash_set), 1)
        self.assertEqual(buckets(hash_set)[7], [7])

    def test_add_collisions(self):
        """Typical: Colliding values share a bucket, in the order they were added"""
        hash_set = build([3, 13, 23, 9])
        self.assertEqual(buckets(hash_set)[3], [3, 13, 23])
        self.assertEqual(buckets(hash_set)[9], [9])
        self.assertEqual(len(hash_set), 4)

    def test_add_duplicate(self):
        """Edge case: Adding a value that's already there changes nothing"""
        hash_set = build([3, 13, 3, 13])
        self.assertEqual(len(hash_set), 2)
        self.assertEqual(buckets(hash_set), [None, None, None, [3, 13], None, None, None, None, None, None])

    def test_add_negative(self):
        """Edge case: Negative values are stored like any other"""
        hash_set = build([-1, -11])
        self.assertEqual(buckets(hash_set)[9], [-1, -11])

    def test_add_custom_hash(self):
        """Typical: A hash function that always gives 0 puts every value in bucket 0"""
        hash_set = build([5, 6, 7], hash_function=lambda x: 0)
        self.assertEqual(buckets(hash_set), [[5, 6, 7]] + [None] * 9)


class TestRemove(unittest.TestCase):

    def test_remove_from_shared_bucket(self):
        """Typical: Removing a value leaves the rest of its bucket in order"""
        hash_set = build([3, 13, 23])
        hash_set.remove(13)
        self.assertEqual(buckets(hash_set)[3], [3, 23])
        self.assertEqual(len(hash_set), 2)
        self.assertFalse(hash_set.contains(13))

    def test_remove_last_value_empties_bucket(self):
        """Edge case: A bucket whose last value is removed goes back to None"""
        hash_set = build([4, 7])
        hash_set.remove(4)
        self.assertIsNone(buckets(hash_set)[4])
        self.assertEqual(len(hash_set), 1)
        self.assertTrue(hash_set.contains(7))

    def test_remove_missing_raises(self):
        """Error case: Removing a value that isn't there raises KeyError"""
        hash_set = build([3, 13])
        with self.assertRaises(KeyError):
            hash_set.remove(23)  # its bucket isn't empty
        with self.assertRaises(KeyError):
            hash_set.remove(5)   # its bucket is empty
        self.assertEqual(len(hash_set), 2)

    def test_remove_twice_raises(self):
        """Error case: A value can only be removed once"""
        hash_set = build([5])
        hash_set.remove(5)
        with self.assertRaises(KeyError):
            hash_set.remove(5)
        self.assertEqual(len(hash_set), 0)


class TestRehash(unittest.TestCase):

    def test_no_rehash_at_load_factor_limit(self):
        """Edge case: 7 values in 10 buckets (0.7) don't trigger a rehash"""
        self.assertEqual(len(build(range(7))._array), 10)

    def test_rehash_when_load_factor_exceeded(self):
        """Typical: The 8th value (0.8 > 0.75) doubles the table, and values move"""
        hash_set = build([0, 1, 2, 3, 4, 5, 6, 17])
        self.assertEqual(len(hash_set._array), 20)
        self.assertEqual(len(hash_set), 8)
        self.assertEqual(buckets(hash_set)[17], [17])  # was in bucket 7 in the old table

    def test_rehash_directly(self):
        """Typical: _rehash doubles the size and splits buckets by the new size"""
        hash_set = build([5, 15, 25, 35])
        hash_set._rehash()
        self.assertEqual(len(hash_set._array), 20)
        self.assertEqual(len(hash_set), 4)
        self.assertEqual(buckets(hash_set)[5], [5, 25])
        self.assertEqual(buckets(hash_set)[15], [15, 35])

    def test_rehash_keeps_hash_function(self):
        """Typical: After a rehash, the same hash_function is used"""
        hash_set = build([1, 2, 3, 4], size=4, hash_function=lambda x: 0)
        self.assertEqual(len(hash_set._array), 8)
        self.assertEqual(buckets(hash_set)[0], [1, 2, 3, 4])

    def test_load_factor_stays_bounded(self):
        """Typical: After every add, the load factor is at most 0.75"""
        hash_set = ChainedIntHashSet(size=2)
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
