# Copyright 2026, Oliver Schneider
#
# Developed for use with the book:
#
#    Data Structures and Algorithms in Python
#    Michael T. Goodrich, Roberto Tamassia, and Michael H. Goldwasser
#    John Wiley & Sons, 2013
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.


def parse_command(command : str) -> tuple:
    """
    parse one command string into an (action, item, price) tuple (given)

    :param command: a command string. The first word is the command:
        "add <item> <price>"  ->  ("add", item, price)       e.g. ("add", "peanut butter", 4.99)
                                  The price is the LAST word, so an item can have several
                                  words. The price is a float.
        "lookup <item>"       ->  ("lookup", item, None)
        "remove <item>"       ->  ("remove", item, None)
        "list"                ->  ("list", None, None)
        anything else         ->  ("unknown", command, None)  (the whole original command)
        "Anything else" includes an unknown command, a missing item or price, a price
        that isn't a number, and extra words after "list".
    :return: the (action, item, price) tuple
    """
    words = command.split()
    name = words[0] if words else ""
    if name == "add" and len(words) >= 3:
        try:
            return ("add", " ".join(words[1:-1]), float(words[-1]))
        except ValueError:
            pass  # the price isn't a number
    elif name in ("lookup", "remove") and len(words) >= 2:
        return (name, " ".join(words[1:]), None)
    elif name == "list" and len(words) == 1:
        return ("list", None, None)
    return ("unknown", command, None)


def read_commands(commands : list) -> list:
    """
    parse every command (given)

    :param commands: a list of command strings
    :return: a list of (action, item, price) tuples, one per command, in order
        (see parse_command)
    """
    return [parse_command(command) for command in commands]


def simulate_inventory(commands : list):
    """
    simulate a grocery store's inventory: run each command in order, starting
    from an empty inventory, and print the result of each one

    :param commands: a list of command strings, read into (action, item, price)
        tuples for you (see parse_command). For each one, print:
        ("add", item, price)       "Added apple: $1.25", or "Updated apple: $1.50" if the
                                   item is already there (its price changes)
        ("lookup", item, None)     "apple: $1.25", or "apple: not in inventory"
        ("remove", item, None)     "Removed apple", or "Can't remove apple: not in inventory"
        ("list", None, None)       every item as "apple: $1.25", one per line, in
                                   alphabetical order, or "Inventory is empty"
        ("unknown", command, None) "Unknown command: <command>", then carry on
        Item names are case-sensitive. Prices are printed with 2 decimal places.

    Choose a map from datastructures/ to store the inventory (item -> price). You may
    NOT use Python's dict. For example:
        from datastructures.search_tree.binary_search_tree import TreeMap
        from datastructures.search_tree.avl_tree import AVLTreeMap
        from datastructures.map.chain_hash_map import ChainHashMap
        from datastructures.map.probe_hash_map import ProbeHashMap
        from datastructures.str_hashmap.chained_str_hashmap import ChainedStrHashMap
        from datastructures.str_hashmap.probing_str_hashmap import ProbingStrHashMap

    Hint: loop with "for action, item, price in parsed_commands:".
    f"${price:.2f}" formats a price.
    """
    parsed_commands = read_commands(commands)

    # Data structure choice: which map did you use, and why? Think about how often
    # each command runs, and what "list" needs.
    raise NotImplementedError("TODO: implement this method")


if __name__ == "__main__":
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

    print()

    simulate_inventory([
        "list",
        "add milk",
        "buy eggs",
        "add eggs 5.49",
        "list",
    ])
