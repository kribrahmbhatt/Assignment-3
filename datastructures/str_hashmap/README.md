# Challenge: Str Hash Map

A **map** stores **key → value** pairs. This challenge turns the [int hash set](../int_hashset/) into a map from **string keys** to **values** (any object), for example fruit → colour. Finish the int hash set first: these classes work the same way, and most of your code carries over.

- [probing_str_hashmap.py](probing_str_hashmap.py): `ProbingStrHashMap` uses **probing**.
- [chained_str_hashmap.py](chained_str_hashmap.py): `ChainedStrHashMap` uses **chaining**.

## What's different from the int hash set

- **Each entry is a `(key, value)` tuple.** The slot is chosen from the **key** only, and searches compare keys only: `entry[0]` is the key, `entry[1]` the value.
- **Putting a key that's already there replaces its value.** The map's length doesn't change, and no rehash happens, because no entry was added. Tuples can't be changed, so replace the whole entry with a new tuple.
- **The default hash code is the key's first character code**, `ord(key[0])`. In a table of size 10, `"apple"` (`ord("a")` is 97) and `"kiwi"` (`ord("k")` is 107) both belong in slot 7. This hash function is deliberately poor: every key starting with the same letter collides, which makes collisions easy to see and reason about. (Real hash functions use every character.)
- **Keys must be non-empty strings.** Every method raises `ValueError` for the key `""` (this check goes in `_slot`).
- **A missing key raises `KeyError`** in `get` and `remove`, like a Python `dict`.

Everything else is the same as the int hash set: the ctypes table, compression with `% len(self._array)`, `probe(i)` with the given `linear_probe` (default) and `quadratic_probe` (including the case where quadratic probing finds no free slot), the `DELETED` marker for probing, buckets that are `None` or a non-empty list for chaining, and rehashing to twice the size when the load factor is more than 0.75.

## Given

The constructor, `_new_array`, `__len__`, `__str__` and `keys()` are given. `print(my_map)` shows every slot, and `my_map.keys()` returns a list of every key in table order (not sorted). The [grocery inventory challenge](../../challenges/grocery_inventory/) can use `keys()`.

## What to implement

Implement these in **both** classes. Each method's docstring has the details and hints.

- `_slot(key, attempt)` (probing) / `_slot(key)` (chaining): the slot index for a key; raise `ValueError` for `""`.
- `get(key)`: return the key's value, or raise `KeyError`.
- `contains(key)`: return `True` if the key is in the map, `False` otherwise.
- `put(key, value)`: add an entry, or replace the value of an existing key. Rehash if a new entry made the load factor more than 0.75.
- `remove(key)`: remove a key and its value, or raise `KeyError`.
- `_rehash()`: move every entry into a new table twice the size.

## Running

```
python -m datastructures.str_hashmap.probing_str_hashmap
python -m datastructures.str_hashmap.chained_str_hashmap
python -m unittest tests.datastructures.str_hashmap.test_probing_str_hashmap
python -m unittest tests.datastructures.str_hashmap.test_chained_str_hashmap
```

The tests look inside the table (e.g. `hash_map._array[7]`) to check where entries are stored, so follow the conventions exactly.
