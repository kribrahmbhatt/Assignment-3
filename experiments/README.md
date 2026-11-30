# Experiments

A space for timing and memory experiments. These aren't graded or tested: they're here to help you connect what your code does with its big-O running time and its memory use.

Two example scripts from the textbook are included. Run them from the repository's root folder.

## experiment_list_size.py

Appends items to a Python list one at a time and prints the list's size in bytes after each append. It shows that a Python list is a **dynamic array**: its memory doesn't grow with every append, but jumps every so often when the list runs out of room and moves to a bigger array.

```
python experiments/experiment_list_size.py        # lengths 0 to 99
python experiments/experiment_list_size.py 500    # lengths 0 to 499
```

## experiment_list_append.py

Times `n` appends to an empty list, for n = 10, 100, 1000, ... and prints the **average time per append in microseconds**. Even though some appends have to move the whole list to a bigger array, the average stays about the same as n grows. That's what **amortized O(1)** means.

```
python experiments/experiment_list_append.py            # up to n = 10,000,000
python experiments/experiment_list_append.py 100000     # up to n = 100,000
```

## Your own experiments

Copy a script and change what it measures. Some ideas that use this assignment's code:

- **Rehashing:** time `add` on your `ProbingIntHashSet` or `ChainedIntHashSet` for growing n. Is the average time per add constant, like the list's append? Print `len(my_set._array)` to see when it doubles.
- **Probing vs. chaining:** compare the two hash sets (or hash maps) on the same values.
- **Linear vs. quadratic probing:** compare `probe=linear_probe` and `probe=quadratic_probe`, especially with a poor hash function (e.g. many values that hash to the same slot).
- **Priority queue:** time `add` and `remove_min` on your `IntPriorityQueue` for growing n, and compare with O(log n).

To use the assignment's code, import it as the tests do (e.g. `from datastructures.int_hashset.probing_int_hashset import ProbingIntHashSet`) and run your script from the root folder as a module, e.g. `python -m experiments.my_experiment`.

Timings vary from run to run and from computer to computer, so look at how they **grow** with n rather than at the exact numbers. For the top-k project's experiments, see [proj_topk/README.md](../proj_topk/README.md).
