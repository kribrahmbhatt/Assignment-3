# Challenge: Int Priority Queue

A **priority queue** stores items with priorities and always gives back the item with the **smallest** priority first, whatever order they were added in. In [int_pq.py](int_pq.py), you'll build `IntPriorityQueue`, a min-oriented priority queue stored as a **binary heap** in an array.

Example: planning what to study for an exam. Each topic gets a priority, and priority 1 is studied before priority 2:

```python
study_list = IntPriorityQueue()
study_list.add(2, "hash maps")
study_list.add(1, "recursion")
study_list.remove_min()   # (1, "recursion")
```

## Conventions

These conventions are used by the given code and the tests:

- **Each item is a `(priority, value)` tuple.** The priority is an `int`; the value can be anything. Compare priorities only: `item[0]`.
- **The heap is a ctypes array**, `self._array`, with the **root at index 1**. Index 0 is never used (it stays `None`), and the items are at indexes 1 to `len(self)`. Every slot after the last item is `None`.
- **Index arithmetic** for the item at index `i`: left child at `2 * i`, right child at `2 * i + 1`, parent at `i // 2`.
- **Heap property:** every item's priority is `<=` its children's priorities, so the smallest is always at the root. Items with **equal priorities can come out in any order**.
- **Swim and sink** restore the heap property after a change:
  - `_swim(i)`: while the item at `i` has a smaller priority than its parent, swap them. Used by `add`.
  - `_sink(i)`: while the item at `i` has a child with a smaller priority, swap it with the **smaller** child. Used by `remove_min`.
- **An empty queue:** `min` and `remove_min` raise `Empty` (from `datastructures.exceptions`).
- **Capacity:** `IntPriorityQueue(size=10)` holds 10 items, so the array has 11 slots. When it's full, `add` calls `_resize`, which doubles the capacity: 21 slots for 20 items.

## Given

The constructor, `_new_array`, `__len__` and `__str__` are given. `print(my_queue)` shows every slot, including index 0.

## What to implement

Each method's docstring has the details and hints.

- `is_empty()`: `True` if there are no items.
- `_parent(i)`, `_left(i)`, `_right(i)`: the index arithmetic above.
- `_swap(i, j)`: swap two items.
- `_swim(i)` and `_sink(i)`: **recursive**. Each has a base case (stop) and a recursive case (swap, then continue from the new index).
- `_resize()`: move the items into an array twice the capacity. Each item keeps its index.
- `add(priority, value)`: resize if full, put the item after the last item, then swim it up.
- `min()`: return the smallest item without removing it.
- `remove_min()`: remove and return the smallest item. Move the last item to the root, set its old slot to `None`, then sink it.

## Compared with `HeapPriorityQueue`

The textbook's [HeapPriorityQueue](../priority_queue/heap_priority_queue.py) (used in the top-k project) is also a min-oriented binary heap. The differences:

| | `IntPriorityQueue` (yours) | `HeapPriorityQueue` (textbook) |
|---|---|---|
| Root | index 1 (children `2i`, `2i+1`, parent `i//2`) | index 0 (children `2j+1`, `2j+2`, parent `(j-1)//2`) |
| Storage | a fixed-size ctypes array that you resize | a Python list that grows by itself (`append`) |
| Items | `(priority, value)` tuples | `_Item` objects with `_key` and `_value` |
| Names | swim / sink | upheap / downheap |
| Structure | one standalone class | inherits from `PriorityQueueBase` |

Both have the same public methods (`add`, `min`, `remove_min`, `is_empty`, `len`) and the same running times: `add` and `remove_min` are O(log n), `min` is O(1).

## Running

```
python -m datastructures.int_pq.int_pq
python -m unittest tests.datastructures.int_pq.test_int_pq
```

The tests look inside the array (e.g. `pq._array[1]`) to check the heap's layout, so follow the conventions exactly.
