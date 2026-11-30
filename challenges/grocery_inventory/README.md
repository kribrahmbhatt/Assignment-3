# Challenge: Grocery Inventory

You're writing the inventory system for a small grocery store. Throughout the day, staff type commands: add an item with its price, change a price, remove an item, look up a price, or list everything in stock. In [grocery_inventory.py](grocery_inventory.py), you'll write one function, `simulate_inventory(commands)`, that runs a list of these commands and prints the result of each.

The interesting part isn't the commands. It's **choosing the data structure** that stores the inventory.

## Commands

`commands` is a list of strings. The first word of each is the command:

| Command | Prints |
|---|---|
| `add <item> <price>` (new item) | `Added apple: $1.25` |
| `add <item> <price>` (item already there) | `Updated apple: $1.50`, and the price changes |
| `lookup <item>` | `apple: $1.50`, or `apple: not in inventory` |
| `remove <item>` | `Removed apple`, or `Can't remove apple: not in inventory` |
| `list` | every item as `apple: $1.50`, one per line, in **alphabetical order**, or `Inventory is empty` |

- **Items can have several words.** In an `add`, the price is the **last** word: `add peanut butter 4.99` adds `peanut butter`.
- **Prices** are printed with 2 decimal places: `add bread 3` prints `Added bread: $3.00`.
- **Item names are case-sensitive**, and alphabetical order compares character codes, so uppercase letters come before lowercase: `Apple`, then `apple`, then `banana`.
- **Anything else prints `Unknown command: <command>`** and the simulation carries on. That includes an unknown command (`buy eggs`), an `add` with no price or a price that isn't a number (`add milk`, `add apple pie`), a `lookup` or `remove` with no item, and `list` with extra words.
- Each call to `simulate_inventory` starts with an empty inventory.

## Example

Input:

```python
simulate_inventory([
    "add apple 1.25",
    "add peanut butter 4.99",
    "add bread 3",
    "lookup apple",
    "add apple 1.5",
    "remove bread",
    "remove milk",
    "lookup bread",
    "list",
])
```

Output:

```
Added apple: $1.25
Added peanut butter: $4.99
Added bread: $3.00
apple: $1.25
Updated apple: $1.50
Removed bread
Can't remove milk: not in inventory
bread: not in inventory
apple: $1.50
peanut butter: $4.99
```

## Choosing a data structure

Store the inventory in a **map** (item → price) from [datastructures/](../../datastructures/). **You may not use Python's `dict`.** Some options (the function's docstring has the import lines):

- a tree map: `TreeMap` or `AVLTreeMap`
- a hash map: your own `ChainedStrHashMap` or `ProbingStrHashMap` from the [str hash map challenge](../../datastructures/str_hashmap/) (use `keys()` to get every item), or the textbook's `ChainHashMap` or `ProbeHashMap`

Several of these work, so compare them. How long does each command take with each map? `add`, `lookup` and `remove` happen all day, but what does `list` need? Write your answer in the "Data structure choice" comment in the function, just below its given first line. It isn't tested, but it's the point of the challenge.

## Given: reading the commands

You don't have to parse the command strings. `parse_command(command)` turns each one into an `(action, item, price)` tuple, and `read_commands(commands)` does this for the whole list:

| Command | Tuple |
|---|---|
| `"add peanut butter 4.99"` | `("add", "peanut butter", 4.99)` |
| `"lookup apple"` | `("lookup", "apple", None)` |
| `"remove apple"` | `("remove", "apple", None)` |
| `"list"` | `("list", None, None)` |
| anything else, e.g. `"buy eggs"` | `("unknown", "buy eggs", None)`: the item is the whole original command |

`simulate_inventory` already starts with `parsed_commands = read_commands(commands)`.

## What to implement

- `simulate_inventory(commands)`, after the given first line: create your map, then loop over the parsed commands (`for action, item, price in parsed_commands:`), update or read the map, and print the result of each. The docstring lists the exact messages. `f"${price:.2f}"` formats a price.

## Running

```
python -m challenges.grocery_inventory.grocery_inventory
python -m unittest tests.challenges.grocery_inventory.test_grocery_inventory
```

The tests compare the printed output line by line, so match the messages exactly.
