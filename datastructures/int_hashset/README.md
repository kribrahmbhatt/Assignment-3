# Challenge: Int Hash Set

A **set** stores values with no duplicates and answers one question quickly: "is this value in the set?" A **hash table** does this by computing, from the value itself, which slot of an array it belongs in, so finding it doesn't mean searching the whole array.

You'll build the same set of integers twice. The two versions differ only in how they handle a **collision**, when two values belong in the same slot:

- [probing_int_hashset.py](probing_int_hashset.py): `ProbingIntHashSet` uses **probing** (open addressing). If a value's slot is taken, it tries other slots, in a fixed order, until it finds a free one.
- [chained_int_hashset.py](chained_int_hashset.py): `ChainedIntHashSet` uses **chaining**. Each slot (a "bucket") holds a list of every value that belongs there.

## Conventions

These conventions are used by the given code and the tests:

- **The table is a ctypes array**, `self._array`, created by the given `_new_array(size)`. It's a fixed-size array that can hold any Python object. Unlike a Python list, it can't grow: to get more room, you make a new, bigger array.
- **Hash code, then compression.** `hash_function(value)` gives a hash code (by default, the value itself), and the slot is `hash_function(value) % len(self._array)`. In a table of size 10, 3, 13 and 23 all belong in slot 3.
- **No duplicates.** Adding a value that's already in the set changes nothing.
- **Removing a missing value raises `KeyError`**, like Python's `set.remove`.
- **Rehashing.** After an `add`, if the **load factor** (number of values ÷ table size) is more than `MAX_LOAD_FACTOR` (0.75), `_rehash` moves every value into a new table twice the size. In a table of size 10, the 8th value triggers it.

### Probing

- Each slot holds `None` (empty), a value, or `DELETED` (a value was removed from here).
- Attempt `i` (0, 1, 2, ...) tries slot `(hash_function(value) % size + probe(i)) % size`. Two probe functions are given at the top of the file:
  - `linear_probe` (the default): offsets 0, 1, 2, 3, ..., so a value whose slot is 3 tries slots 3, 4, 5, 6, ..., wrapping around to 0 after the last slot.
  - `quadratic_probe`: offsets 0, 1, 4, 9, 16, ..., so it tries slots 3, 4, 7, 2 (12 % 10), 9 (19 % 10), .... Values that collide spread out faster, so long runs of full slots ("clusters") are less likely.
  - Use one with `ProbingIntHashSet(probe=quadratic_probe)`. Your code calls `self._probe(attempt)`, so it works with either.
  - **A catch with quadratic probing:** it doesn't always reach every slot. In a table of size 10, `i * i % 10` is only ever 0, 1, 4, 5, 6 or 9, so a value can be tried in only 6 of the 10 slots. If all of those are full, `add` finds no free slot even though the table isn't full. In that case, `add` rehashes and tries again (see the hint in `add`). Linear probing always reaches every slot.
- A search stops at a `None` slot: if the value were in the set, it would have been put there or earlier.
- **Why `DELETED`?** Add 3 and then 13 to a table of size 10: 13 goes in slot 4, because 3 is in slot 3. Now remove 3. If slot 3 became `None`, a search for 13 would stop there and wrongly report that 13 isn't in the set. `DELETED` tells the search to keep going, and `add` can reuse the slot.

### Chaining

- Each bucket holds `None` (empty) or a non-empty Python list, with values in the order they were added. A bucket whose last value is removed goes back to `None`.

## Given

The constructor, `_new_array`, `__len__` and `__str__` are given, as are `linear_probe` and `quadratic_probe` in the probing file. `print(my_set)` shows every slot, which helps when debugging.

## What to implement

Implement these in **both** classes. Each method's docstring has the details and hints, and the two versions are almost identical, so finish one before starting the other.

- `_slot(value, attempt)` (probing) / `_slot(value)` (chaining): the slot index for a value.
- `contains(value)`: return `True` if the value is in the set, `False` otherwise.
- `add(value)`: add a value (if it isn't already there), then rehash if the load factor is now more than 0.75.
- `remove(value)`: remove a value, or raise `KeyError` if it isn't there.
- `_rehash()`: move every value into a new table twice the size. Every value's slot changes, because the size is part of the slot calculation.

## Running

```
python -m datastructures.int_hashset.probing_int_hashset
python -m datastructures.int_hashset.chained_int_hashset
python -m unittest tests.datastructures.int_hashset.test_probing_int_hashset
python -m unittest tests.datastructures.int_hashset.test_chained_int_hashset
```

The tests look inside the table (e.g. `hash_set._array[3]`) to check where values are stored, so follow the conventions exactly.
