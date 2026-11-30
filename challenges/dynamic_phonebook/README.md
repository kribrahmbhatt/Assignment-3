# Challenge: Dynamic Phonebook (a tree map)

A **map** stores **key → value** pairs. In [phonebook.py](phonebook.py), you'll build a phonebook as a binary search tree map:

- **Key:** a name (a `str`), e.g. `"Chandler Bing"`
- **Value:** a `Contact` object with `.email` and `.phone` (both `str`)

This builds on the [BST challenge](../bst/), with two differences:

1. **Each node holds a key and a value**, but the tree is ordered by the keys only.
2. **The keys are strings**, compared in lexicographic (dictionary) order with `<` and `>`. For example, `"Chandler Bing" < "Monica Geller"`. Comparison is case-sensitive, and every uppercase letter comes before every lowercase letter, so `"Ross Geller" < "ross Geller"`.

There are **no duplicate keys**: inserting a name that is already in the phonebook replaces its contact.

## Worked example

`contains(name)` and its helper `_contains_rec` are given and complete. Read them first: most of the other methods follow the same pattern.

## What to implement

Each method has a recursive helper, and both are described in their docstrings.

- `insert(name, email, phone)`: add a contact, or replace the contact if the name already exists.
- `lookup(name)`: return the `Contact` for a name, or `None` if the name isn't in the phonebook.
- `delete(name)`: remove a name and its contact. If the name isn't there, do nothing. With two children, use the in-order predecessor as in the BST challenge, and remember to copy **both** the name and the contact.
- `print_in_order()`: print every contact in alphabetical order, one per line, as `Name: email, phone`:
  ```
  Chandler Bing: chandler.bing@example.com, 555-0101
  Monica Geller: monica.geller@example.com, 555-0102
  ```
- `__len__()`: the number of contacts, counted recursively. This lets you write `len(phonebook)`.

## Running

```
python -m challenges.dynamic_phonebook.phonebook
python -m unittest tests.challenges.dynamic_phonebook.test_phonebook
```
