# Project: Top-k Spotify Artists

Which artists appear most often in the Spotify charts? In this project you'll answer that question with several different data structures and algorithms, and see how their performance compares on a large data set.

The data set has one row per song per chart per day. Each row has an `artists` column listing the song's artists. Each artist's **count** is the number of chart appearances (rows) they're in.

The work has two steps, both in [spotify_main.py](spotify_main.py):

1. **Count** each artist's chart appearances in a map (artist name → count). This is `populate_dictionary`, which is given.
2. **Find the top k** artists with the highest counts. This is `find_top_k`.

## What to implement

### 1. Map strategies: `initialize_dictionary(strategy)`

Return a new, empty map for each strategy. The two table maps are given. Add the rest, using the classes in [datastructures/](../datastructures/):

| Strategy | Map |
|---|---|
| `"bst"` | `TreeMap`: a binary search tree that is not balanced |
| `"avl_tree"` | `AVLTreeMap`: a balanced binary search tree |
| `"chain_hashmap"` | `ChainHashMap`: a hash map with separate chaining |
| `"probe_hashmap"` | `ProbeHashMap`: a hash map with linear probing |
| `"builtin_dict"` | Python's built-in `dict` |

### 2. Top-k strategies

`find_top_k(dictionary, strategy, k)` is given. It times the strategy you choose and returns the answer in `time_stats['top_k']`. Implement the three functions it calls:

- `top_k_bruteforce(dictionary, k)`: make k passes over the map, each one finding the artist with the largest count that hasn't been chosen yet.
- `top_k_priority_queue(dictionary, k, pq)`: add every artist to the priority queue `pq`, then remove the top k. The same function is used with an `UnsortedPriorityQueue` and a `HeapPriorityQueue`, because both have the same methods.
- `top_k_sorted(dictionary, k)`: the baseline. Sort every artist with Python's `sorted()` and keep the first k.

Each function returns a list of `(artist, count)` tuples, from the highest count to the lowest. **Ties are broken alphabetically by artist name**, so every strategy gives exactly the same answer. If k is larger than the number of artists, return every artist.

**Hint:** the priority queues are *min*-oriented (`remove_min`). The tuple `(-count, artist)` is smaller for higher-ranked artists, and tuples are compared one element at a time, so the name breaks ties. The docstrings have more hints.

## Data

A small sample, [data/charts5000.csv](data/charts5000.csv) (5,000 rows), is included and is used by the tests. The full data set (https://www.kaggle.com/datasets/jfreyberg/spotify-chart-data) is much larger. To download it into `data/charts.csv`, run this from the repository's root folder:

```
python -m proj_topk.download_data
```

The full data set is large; don't commit it (it's already in `.gitignore`).

## Running

Run every command from the repository's root folder:

```
python -m proj_topk.spotify_main
python -m unittest tests.proj_topk.test_spotify_main
```

`spotify_main.py`'s main section prints the top 20 artists from the sample. Switch `filename` to use the full data set.

## Experiments

`dictionary_experiment_1` and `topk_experiment_1` are example experiments. They time the strategies on growing samples of the data and save the results as CSV files in `proj_topk/results/`. Use them, and your own experiments in [experiments/](../experiments/), to explore how each strategy's time grows with n and k, and how that relates to its big-O running time. Some strategies (e.g. `unsorted_table_map` on the full data set) are slow, so start small.

**Try it:** `dictionary_experiment_1` compares only three map strategies (`unsorted_table_map`, `bst` and `chain_hashmap`). Extend it to all seven. Which strategies grow the way you'd expect from their big-O running time, and which surprise you?

The project is graded on your code, by the tests. The experiments are for your own learning.
