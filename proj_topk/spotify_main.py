# Student name:
# Student ID:
# Assignment 3 (MSE 240)
# We're going to find the top k artists on Spotify using different data structures and algorithms.



# data processing imports
import pandas
import ast

# experiment imports
import time
import os

# map imports
from datastructures.map.unsorted_table_map import UnsortedTableMap
from datastructures.map.sorted_table_map import SortedTableMap
from datastructures.search_tree.binary_search_tree import TreeMap
from datastructures.search_tree.avl_tree import AVLTreeMap
from datastructures.map.chain_hash_map import ChainHashMap
from datastructures.map.probe_hash_map import ProbeHashMap

# priority queue imports
from datastructures.priority_queue.unsorted_priority_queue import UnsortedPriorityQueue
from datastructures.priority_queue.heap_priority_queue import HeapPriorityQueue

# CONSTANTS
DEFAULT_RANDOM_SEED = 20241123

# paths are relative to this file, so the script works from any working directory
# run from the repository root with: python -m proj_topk.spotify_main
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(PROJECT_DIR, "data")
RESULTS_DIR = os.path.join(PROJECT_DIR, "results")


###############
# CORE LOGIC  #
###############

def initialize_dictionary(strategy : str):
    """Initializes an empty dictionary/map object

        strategy: one of
            "unsorted_table_map" - UnsortedTableMap (given)
            "sorted_table_map"   - SortedTableMap (given)
            "bst"                - TreeMap, a binary search tree that is not balanced
            "avl_tree"           - AVLTreeMap, a balanced binary search tree
            "chain_hashmap"      - ChainHashMap, a hash map with separate chaining
            "probe_hashmap"      - ProbeHashMap, a hash map with linear probing
            "builtin_dict"       - Python's built-in dict

        returns a new, empty map object
        raises a ValueError for an unrecognized strategy
    """
    if strategy == "unsorted_table_map":
        return UnsortedTableMap()
    if strategy == "sorted_table_map":
        return SortedTableMap()
    raise NotImplementedError("TODO: implement this method")


def populate_dictionary(dataframe, dictionary) -> dict:
    """ populate_dictionary
        Populates a dictionary (aka map) object from data in a dataframe

        dataframe:  a pandas DataFrame object representing Spotify data
        dictionary: an initialized, empty dictionary/map object

        returns a dictionary with timing data
    """
    # setup timing data dictionary
    time_stats = {}
    time_stats['total_time'] = 0.0
    time_stats['lookup_time_total_ns'] = 0.0
    time_stats['lookup_n'] = 0
    time_stats['add_time_total_ns'] = 0.0
    time_stats['add_n'] = 0
    
    # start timer for overall time
    total_time_start_s = time.process_time()
    for artist_list_str in dataframe['artists']: # for each record
        artist_list = ast.literal_eval(artist_list_str) # evaluate literal from string
        for artist in artist_list: # for each artist in the artist list

            #first lookup: check if an artist is in the data structure
            lookup_start_time = time.process_time_ns()
            artist_in_dictionary = (artist in dictionary)
            lookup_end_time = time.process_time_ns()
            time_stats['lookup_time_total_ns'] += lookup_end_time-lookup_start_time
            time_stats['lookup_n'] += 1

            # if object is in the dictionary
            if artist_in_dictionary:
                # second lookup to increment the play count
                lookup_start_time = time.process_time_ns()
                dictionary[artist] += 1
                lookup_end_time = time.process_time_ns()

                # update stats
                time_stats['lookup_time_total_ns'] += lookup_end_time-lookup_start_time
                time_stats['lookup_n'] += 1
            else:
                # not in the dictionary, need to add the artist
                add_start_time = time.process_time_ns()
                dictionary[artist] = 1
                add_end_time = time.process_time_ns()

                #update stats
                time_stats['add_time_total_ns'] += add_end_time-add_start_time
                time_stats['add_n'] += 1
    total_time_end_s = time.process_time()

    # calculate averages and total time
    time_stats['total_time'] = total_time_end_s - total_time_start_s
    time_stats['lookup_time_avg_ns'] = time_stats['lookup_time_total_ns']/time_stats['lookup_n']
    time_stats['add_time_avg_ns'] = time_stats['add_time_total_ns']/time_stats['add_n']
    return time_stats


TOP_K_STRATEGIES = ["bruteforce", "unsorted_priorityqueue", "heap_priorityqueue", "sorted"]


def find_top_k(dictionary, strategy, k=20, print_output=True) -> dict:
    """ find_top_k
        Finds the top k Spotify artists from a populated dictionary/map object

        dictionary: a populated dictionary/map object (artist name -> number of chart appearances)
        strategy: one of TOP_K_STRATEGIES
            "bruteforce"             - k passes over the map, each finding the next largest count
            "unsorted_priorityqueue" - add every artist to an UnsortedPriorityQueue, remove the top k
            "heap_priorityqueue"     - add every artist to a HeapPriorityQueue, remove the top k
            "sorted"                 - baseline: Python's built-in sorted()
        k: the number of top artists to find (default 20)
        print_output: boolean value indicating whether output should be printed (default True)

        returns a dictionary with timing data; time_stats['top_k'] holds the answer as a list
        of (artist, count) tuples, ordered from the highest count to the lowest.
        Ties are broken alphabetically by artist name, so every strategy gives the same answer.
        If k is larger than the number of artists, every artist is returned.
    """

    # setup timing data dictionary
    time_stats = {}
    time_stats['n'] = len(dictionary)
    time_stats['strategy'] = strategy
    time_stats['k'] = k
    time_stats['total_time_s'] = 0.0

    # start timer for overall time
    start_time_s = time.process_time()
    if strategy == "bruteforce":
        top_k = top_k_bruteforce(dictionary, k)
    elif strategy == "unsorted_priorityqueue":
        top_k = top_k_priority_queue(dictionary, k, UnsortedPriorityQueue())
    elif strategy == "heap_priorityqueue":
        top_k = top_k_priority_queue(dictionary, k, HeapPriorityQueue())
    elif strategy == "sorted":
        top_k = top_k_sorted(dictionary, k)
    else:
        raise ValueError(f"Unrecognized top k strategy '{strategy}'.")
    end_time_s = time.process_time()

    # calculate total time (printing is not included)
    time_stats['total_time_s'] = end_time_s - start_time_s
    time_stats['top_k'] = top_k

    if print_output:
        for rank, (artist, count) in enumerate(top_k, start=1):
            print(f"{rank}. {artist} has {count} chart appearances.")

    return time_stats


def top_k_bruteforce(dictionary, k) -> list:
    """ top_k_bruteforce
        Finds the top k artists by making k passes over the dictionary. Each pass looks
        at every artist and finds the one with the largest count that has not already
        been chosen.

        dictionary: a populated dictionary/map object (artist name -> count)
        k: the number of top artists to find

        returns a list of (artist, count) tuples, highest count first, ties broken
        alphabetically by artist name

        Hint: an artist A ranks above artist B if A's count is larger, or the counts are
        equal and A's name comes first alphabetically. Comparing the tuples (-count, artist)
        with < does exactly that. Keep track of the artists you have already chosen.
    """
    raise NotImplementedError("TODO: implement this method")


def top_k_priority_queue(dictionary, k, pq) -> list:
    """ top_k_priority_queue
        Finds the top k artists using a priority queue: add every artist, then remove
        the k artists with the highest counts.

        dictionary: a populated dictionary/map object (artist name -> count)
        k: the number of top artists to find
        pq: an empty priority queue (e.g. UnsortedPriorityQueue or HeapPriorityQueue).
            The same code works for any priority queue, because they all share the
            same methods: add(key, value), min(), remove_min() and len().

        returns a list of (artist, count) tuples, highest count first, ties broken
        alphabetically by artist name

        Hint: these priority queues are MIN-oriented: remove_min() removes the item with
        the SMALLEST key. To remove the largest counts first, use a key that is smaller
        for higher-ranked artists, e.g. the tuple (-count, artist). Tuples are compared
        one element at a time, so the artist name breaks ties.
    """
    raise NotImplementedError("TODO: implement this method")


def top_k_sorted(dictionary, k) -> list:
    """ top_k_sorted
        Baseline: finds the top k artists by sorting every artist with Python's
        built-in sorted() and keeping the first k.

        dictionary: a populated dictionary/map object (artist name -> count)
        k: the number of top artists to find

        returns a list of (artist, count) tuples, highest count first, ties broken
        alphabetically by artist name

        Hint: sorted() takes a key function, e.g. sorted(pairs, key=lambda pair: ...).
    """
    raise NotImplementedError("TODO: implement this method")




#########################
# EXPERIMENT FUNCTIONS  #
#########################



def save_results_to_csv(results : list[dict], prefix : str):
    """ save_results
        saves the results of an experiment to proj_topk/results/

        results: a list a dictionaries representing each row in the results
        prefix: a string for the file prefix
    """
    os.makedirs(RESULTS_DIR, exist_ok=True)
    topk_results_df = pandas.DataFrame(results)
    results_filename = f"{prefix.strip()}-{time.strftime('%Y-%m-%d-%H-%M-%S')}.csv"
    topk_results_df.to_csv(os.path.join(RESULTS_DIR, results_filename), index=False)


def dictionary_experiment_1(dataframe, print_output=True):
    """Example function that compares dictionary/map data structures
        dataframe: a pandas dataframe containing the full data set
        print_output: boolean value indicating whether output of current status should be printed (default True)
    """

    # setup experiment variables
    results = []
    experiment_step = len(dataframe)//20

    for n in range(experiment_step, len(dataframe), experiment_step):
        # setup data
        dataframe_sampled = dataframe.sample(n=n,random_state=DEFAULT_RANDOM_SEED) # sample the dataframe to be size n
        for strategy in ["unsorted_table_map", "bst", "chain_hashmap"]:
            dictionary = initialize_dictionary(strategy)
            # populate dictionary for given size and strategy
            result_populating = populate_dictionary(dataframe_sampled, dictionary)
            result_populating['n'] = n
            result_populating['strategy'] = strategy
            results.append(result_populating)
            
            if print_output:
                print(f"{strategy} (n={n}):")
                print(f"\tPopulating the dictionary took {result_populating['total_time']} seconds.")
                print(f"\t{result_populating['lookup_n']} lookups took an average of {result_populating['lookup_time_avg_ns']}ns")
                print(f"\t{result_populating['add_n']} adds took an average of {result_populating['add_time_avg_ns']}ns")
    save_results_to_csv(results, "dictionary")


def topk_experiment_1(dataframe, dictionary_strategy, print_output=True):
    """Example function that compares finding the top k Spotify artists
        dataframe: a pandas dataframe containing the full data set
        print_output: boolean value indicating whether output of current status should be printed (default True)
    """

    # setup experiment variables
    results_topk = [] #list to track results
    step_n = len(dataframe)//10 # step through 10 equal sizes of the data set

    # loop through dataset sizes
    for n in range(step_n, len(dataframe), step_n):
        # setup data
        dataframe_sampled = dataframe.sample(n=n,random_state=DEFAULT_RANDOM_SEED) # sample the dataframe to be size n
        dictionary = initialize_dictionary(dictionary_strategy)
        populate_dictionary(dataframe_sampled, dictionary) # build the dictionary
        
        #loop through strategies
        for strategy in TOP_K_STRATEGIES:
            # loop through k values if relevant:
            for k in [20]:
                #run experiment
                if print_output:
                    print(f"Top-k strategy '{strategy}'\t(n={n} k={k})")
                time_stats = find_top_k(dictionary, strategy, k=k, print_output=False)
                results_topk.append(time_stats)
    # save output into a file
    save_results_to_csv(results_topk, prefix="topk")



##################
# MAIN FUNCTION  #
##################
    
if __name__ == "__main__":

    filename = os.path.join(DATA_DIR, "charts5000.csv") # small file for debugging
    # filename = os.path.join(DATA_DIR, "charts.csv") # full data set (see download_data.py)

    with open(filename) as input_file:
        # read in data
        dataframe = pandas.read_csv(input_file)


        #
        # experiments
        #

        # dictionary_experiment_1(dataframe)
        # topk_experiment_1(dataframe, "unsorted_table_map")


        #
        # find the top k 
        #

        # generate the dictionary
        dictionary = initialize_dictionary("unsorted_table_map")
        populate_dictionary(dataframe, dictionary)

        # find the top k
        find_top_k(dictionary, "bruteforce", k=20, print_output=True)


   
   
