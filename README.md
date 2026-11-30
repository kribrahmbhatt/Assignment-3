# MSE 240 Assignment 3: Recursion, Trees and Maps

This assignment has nine short **challenges** that practise recursion, binary trees, hashing, heaps and choosing a data structure, and a **project** that uses map and priority queue data structures to find the top Spotify artists.

| Part | Folder | What you do |
|---|---|---|
| Print stars | [challenges/print_stars/](challenges/print_stars/) | Write recursive versions of star-printing functions |
| Crawl | [challenges/crawl/](challenges/crawl/) | Debug a recursive directory crawler |
| Binary search tree | [challenges/bst/](challenges/bst/) | Write in-order printing, search, delete, height, validation and mirror for an integer BST |
| Dynamic phonebook | [challenges/dynamic_phonebook/](challenges/dynamic_phonebook/) | Build a phonebook as a binary search tree map (names → contacts) |
| Expression tree | [challenges/expr_tree/](challenges/expr_tree/) | Parse, print and compute arithmetic expressions stored as trees |
| Int hash set | [datastructures/int_hashset/](datastructures/int_hashset/) | Build a set of integers as a hash table, with probing and with chaining |
| Str hash map | [datastructures/str_hashmap/](datastructures/str_hashmap/) | Turn the hash set into a map from string keys to values |
| Int priority queue | [datastructures/int_pq/](datastructures/int_pq/) | Build a min-heap priority queue in an array, with swim and sink |
| Grocery inventory | [challenges/grocery_inventory/](challenges/grocery_inventory/) | Simulate a store's inventory commands, choosing the map that suits them |
| Top-k project | [proj_topk/](proj_topk/) | Find the top k Spotify artists with different maps and strategies |

Each folder has its own README with the details. Due dates, submission and the mark breakdown are on the course site.

## Setup

You need Python 3.10 or newer. Run these commands from the repository's root folder.

**Optional, but recommended:** create a virtual environment, so this assignment's packages stay separate from your other projects:

```
python -m venv .venv
```

Then activate it. Do this every time you open a new terminal for this assignment.

- macOS / Linux: `source .venv/bin/activate`
- Windows (PowerShell): `.venv\Scripts\Activate.ps1`
- Windows (Command Prompt): `.venv\Scripts\activate.bat`

Your prompt then starts with `(.venv)`. VS Code usually finds `.venv` by itself and offers to use it. If not, run **Python: Select Interpreter** from the Command Palette and choose the one in `.venv`. The `.venv` folder is already in `.gitignore`, so don't commit it.

Install the required packages:

```
pip install -r requirements.txt
```

If `python` isn't found on macOS or Linux, use `python3` instead (only needed before the virtual environment is active).

## Running the tests

The tests in [tests/](tests/) are the same tests used for grading. Run every command from the repository's **root folder**.

Run all the tests:

```
python -m unittest discover -s tests -t .
```

Run the tests for one part, e.g. the BST challenge:

```
python -m unittest tests.challenges.bst.test_bst
```

Add `-v` to see each test's name and description.

**In VS Code**, open the repository's root folder, then open the Testing panel (the flask icon). The tests are already set up in `.vscode/settings.json`.

To run a program in VS Code (e.g. `proj_topk/spotify_main.py`), use the Run and Debug panel (the play icon with a bug), pick a configuration from the dropdown and press the green arrow (or F5). The configurations are set up in `.vscode/launch.json`:

- **Top-k project: spotify_main** and **Top-k project: download data** run the project scripts.
- **Current file** runs whichever file is open in the editor, e.g. a challenge's main section.

The plain "Run Python File" button doesn't work for files in subfolders, because their imports (e.g. `from datastructures...`) start from the repository's root folder.

At the start, most tests fail with `NotImplementedError`. Tests of code you are given (e.g. `insert` in the BST challenge) already pass.

## Rules

- Write your code in the methods that raise `NotImplementedError`. Each one has a docstring that explains exactly what it should do, often with hints.
- Do not change the names or parameters of the given functions, classes and methods, because the tests call them. You may add your own helper functions.
- Do not change the tests. You may add your own tests in separate files.
- Where a challenge asks for recursion, solve it with recursion. That is the point of the exercise, even when a loop would be shorter.

## Repository layout

- `challenges/`: six of the challenges
- `proj_topk/`: the top-k project and its data
- `datastructures/`: data structures from the textbook (Goodrich, Tamassia and Goldwasser, *Data Structures and Algorithms in Python*), used by the project, and the challenges in which you build your own (`int_hashset/`, `str_hashmap/` and `int_pq/`)
- `tests/`: the tests, in folders that match the folders above
- `experiments/`: example timing scripts, and a space for your own experiments (not graded; see its [README](experiments/README.md))

## Generative AI use

Describe any use of generative AI tools (e.g. ChatGPT, Copilot, Claude) for this assignment: which tools, which parts, and how you used them. If you did not use any, write "None".

> _Replace this line with your description._
