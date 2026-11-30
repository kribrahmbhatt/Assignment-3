import unittest
import ast
import os
from collections import Counter
from io import StringIO
from contextlib import redirect_stdout

import pandas

from proj_topk import spotify_main
from proj_topk.spotify_main import (initialize_dictionary, populate_dictionary, find_top_k,
                                    TOP_K_STRATEGIES, DATA_DIR)
from datastructures.map.unsorted_table_map import UnsortedTableMap
from datastructures.map.sorted_table_map import SortedTableMap
from datastructures.search_tree.binary_search_tree import TreeMap
from datastructures.search_tree.avl_tree import AVLTreeMap
from datastructures.map.chain_hash_map import ChainHashMap
from datastructures.map.probe_hash_map import ProbeHashMap


DICTIONARY_STRATEGIES = ["unsorted_table_map", "sorted_table_map", "bst", "avl_tree",
                         "chain_hashmap", "probe_hashmap", "builtin_dict"]

# a small set of artist counts with ties (Drake/Rihanna, and Adele/Coldplay/Queen)
SMALL_COUNTS = {"Rihanna": 7, "Drake": 7, "Adele": 2, "Ed Sheeran": 9,
                "Queen": 2, "Coldplay": 2, "Billie Eilish": 5}
SMALL_TOP_ALL = [("Ed Sheeran", 9), ("Drake", 7), ("Rihanna", 7), ("Billie Eilish", 5),
                 ("Adele", 2), ("Coldplay", 2), ("Queen", 2)]


def make_dictionary(strategy, counts):
    """Builds a map of the given strategy containing counts."""
    dictionary = initialize_dictionary(strategy)
    for artist, count in counts.items():
        dictionary[artist] = count
    return dictionary


class TestInitializeDictionary(unittest.TestCase):

    def test_given_strategies(self):
        """Typical: the given strategies create the right map classes"""
        self.assertIsInstance(initialize_dictionary("unsorted_table_map"), UnsortedTableMap)
        self.assertIsInstance(initialize_dictionary("sorted_table_map"), SortedTableMap)

    def test_tree_strategies(self):
        """Typical: the tree strategies create a TreeMap and an AVLTreeMap"""
        bst = initialize_dictionary("bst")
        self.assertIsInstance(bst, TreeMap)
        self.assertNotIsInstance(bst, AVLTreeMap)  # bst should not be balanced
        self.assertIsInstance(initialize_dictionary("avl_tree"), AVLTreeMap)

    def test_hash_map_strategies(self):
        """Typical: the hash map strategies create a ChainHashMap and a ProbeHashMap"""
        self.assertIsInstance(initialize_dictionary("chain_hashmap"), ChainHashMap)
        self.assertIsInstance(initialize_dictionary("probe_hashmap"), ProbeHashMap)

    def test_builtin_dict(self):
        """Typical: builtin_dict creates a Python dict"""
        self.assertIsInstance(initialize_dictionary("builtin_dict"), dict)

    def test_new_and_empty(self):
        """Edge case: each call returns a new, empty map"""
        for strategy in DICTIONARY_STRATEGIES:
            with self.subTest(strategy=strategy):
                first = initialize_dictionary(strategy)
                second = initialize_dictionary(strategy)
                self.assertEqual(len(first), 0)
                self.assertIsNot(first, second)

    def test_unknown_strategy(self):
        """Error case: an unrecognized strategy raises ValueError"""
        with self.assertRaises(ValueError):
            initialize_dictionary("linked_list")


class TestPopulateDictionary(unittest.TestCase):

    def setUp(self):
        # artists are stored as the text of a Python list, as in the real data set
        self.dataframe = pandas.DataFrame({"artists": [
            "['Rihanna', 'Drake']",
            "['Drake']",
            "['Ed Sheeran']",
            "['Rihanna', 'Calvin Harris']",
            "['Drake', 'Rihanna', 'Future']",
        ]})
        self.expected = {"Rihanna": 3, "Drake": 3, "Ed Sheeran": 1, "Calvin Harris": 1, "Future": 1}

    def test_counts_every_strategy(self):
        """Typical: every map strategy counts each artist's appearances, including songs with several artists"""
        for strategy in DICTIONARY_STRATEGIES:
            with self.subTest(strategy=strategy):
                dictionary = initialize_dictionary(strategy)
                populate_dictionary(self.dataframe, dictionary)
                self.assertEqual(len(dictionary), len(self.expected))
                for artist, count in self.expected.items():
                    self.assertEqual(dictionary[artist], count)

    def test_timing_stats(self):
        """Typical: the timing data counts lookups and adds"""
        stats = populate_dictionary(self.dataframe, initialize_dictionary("builtin_dict"))
        self.assertEqual(stats["add_n"], 5)       # five different artists
        self.assertEqual(stats["lookup_n"], 9 + 4)  # one lookup per appearance, plus one per repeat


class TestFindTopK(unittest.TestCase):

    def test_small_all_strategies(self):
        """Typical: every top-k strategy finds the correct top 3 with every map strategy"""
        for dictionary_strategy in DICTIONARY_STRATEGIES:
            for strategy in TOP_K_STRATEGIES:
                with self.subTest(dictionary=dictionary_strategy, strategy=strategy):
                    dictionary = make_dictionary(dictionary_strategy, SMALL_COUNTS)
                    stats = find_top_k(dictionary, strategy, k=3, print_output=False)
                    self.assertEqual(stats["top_k"], SMALL_TOP_ALL[:3])

    def test_ties_broken_alphabetically(self):
        """Edge case: artists with equal counts are ordered alphabetically"""
        for strategy in TOP_K_STRATEGIES:
            with self.subTest(strategy=strategy):
                dictionary = make_dictionary("builtin_dict", SMALL_COUNTS)
                stats = find_top_k(dictionary, strategy, k=6, print_output=False)
                self.assertEqual(stats["top_k"], SMALL_TOP_ALL[:6])

    def test_k_larger_than_n(self):
        """Edge case: if k is larger than the number of artists, every artist is returned"""
        for strategy in TOP_K_STRATEGIES:
            with self.subTest(strategy=strategy):
                dictionary = make_dictionary("chain_hashmap", SMALL_COUNTS)
                stats = find_top_k(dictionary, strategy, k=100, print_output=False)
                self.assertEqual(stats["top_k"], SMALL_TOP_ALL)

    def test_k_zero(self):
        """Edge case: k = 0 returns an empty list"""
        for strategy in TOP_K_STRATEGIES:
            with self.subTest(strategy=strategy):
                dictionary = make_dictionary("avl_tree", SMALL_COUNTS)
                self.assertEqual(find_top_k(dictionary, strategy, k=0, print_output=False)["top_k"], [])

    def test_empty_dictionary(self):
        """Edge case: an empty dictionary has no top artists"""
        for strategy in TOP_K_STRATEGIES:
            with self.subTest(strategy=strategy):
                dictionary = initialize_dictionary("sorted_table_map")
                self.assertEqual(find_top_k(dictionary, strategy, k=5, print_output=False)["top_k"], [])

    def test_dictionary_unchanged(self):
        """Edge case: finding the top k does not change the dictionary"""
        for strategy in TOP_K_STRATEGIES:
            with self.subTest(strategy=strategy):
                dictionary = make_dictionary("probe_hashmap", SMALL_COUNTS)
                find_top_k(dictionary, strategy, k=4, print_output=False)
                self.assertEqual(len(dictionary), len(SMALL_COUNTS))
                for artist, count in SMALL_COUNTS.items():
                    self.assertEqual(dictionary[artist], count)

    def test_time_stats(self):
        """Typical: the returned dictionary includes the timing information"""
        dictionary = make_dictionary("builtin_dict", SMALL_COUNTS)
        stats = find_top_k(dictionary, "sorted", k=2, print_output=False)
        self.assertEqual(stats["n"], len(SMALL_COUNTS))
        self.assertEqual(stats["k"], 2)
        self.assertEqual(stats["strategy"], "sorted")
        self.assertGreaterEqual(stats["total_time_s"], 0)

    def test_print_output(self):
        """Typical: print_output=True prints one ranked line per artist"""
        dictionary = make_dictionary("builtin_dict", SMALL_COUNTS)
        captured = StringIO()
        with redirect_stdout(captured):
            find_top_k(dictionary, "heap_priorityqueue", k=2, print_output=True)
        self.assertEqual(captured.getvalue(),
                         "1. Ed Sheeran has 9 chart appearances.\n"
                         "2. Drake has 7 chart appearances.\n")

    def test_unknown_strategy(self):
        """Error case: an unrecognized top-k strategy raises ValueError"""
        with self.assertRaises(ValueError):
            find_top_k(make_dictionary("builtin_dict", SMALL_COUNTS), "random", k=3, print_output=False)


class TestSampleData(unittest.TestCase):
    """Uses the small sample of the real data set in proj_topk/data/charts5000.csv"""

    @classmethod
    def setUpClass(cls):
        cls.dataframe = pandas.read_csv(os.path.join(DATA_DIR, "charts5000.csv"))
        # compute the expected answer independently with collections.Counter
        counts = Counter()
        for artist_list_str in cls.dataframe["artists"]:
            counts.update(ast.literal_eval(artist_list_str))
        cls.counts = counts
        cls.expected_top_20 = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:20]

    def test_populate_matches_counter(self):
        """Typical: populating a hash map gives the same counts as Counter"""
        dictionary = initialize_dictionary("chain_hashmap")
        populate_dictionary(self.dataframe, dictionary)
        self.assertEqual(len(dictionary), len(self.counts))
        for artist, count in self.counts.items():
            self.assertEqual(dictionary[artist], count)

    def test_top_20_all_strategies(self):
        """Typical: every top-k strategy finds the same top 20 artists"""
        dictionary = initialize_dictionary("builtin_dict")
        populate_dictionary(self.dataframe, dictionary)
        for strategy in TOP_K_STRATEGIES:
            with self.subTest(strategy=strategy):
                stats = find_top_k(dictionary, strategy, k=20, print_output=False)
                self.assertEqual(stats["top_k"], self.expected_top_20)


if __name__ == "__main__":
    unittest.main()
