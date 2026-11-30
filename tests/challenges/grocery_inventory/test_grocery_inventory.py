import unittest
from io import StringIO
from contextlib import redirect_stdout
from challenges.grocery_inventory.grocery_inventory import simulate_inventory, parse_command, read_commands


def run(commands):
    """Returns the lines that simulate_inventory(commands) prints."""
    captured = StringIO()
    with redirect_stdout(captured):
        simulate_inventory(commands)
    return captured.getvalue().splitlines()


class TestGiven(unittest.TestCase):
    """parse_command and read_commands are given."""

    def test_parse_valid_commands(self):
        """Given: Each valid command becomes an (action, item, price) tuple"""
        self.assertEqual(parse_command("add apple 1.25"), ("add", "apple", 1.25))
        self.assertEqual(parse_command("add peanut butter 4.99"), ("add", "peanut butter", 4.99))
        self.assertEqual(parse_command("add bread 3"), ("add", "bread", 3.0))
        self.assertEqual(parse_command("lookup peanut butter"), ("lookup", "peanut butter", None))
        self.assertEqual(parse_command("remove apple"), ("remove", "apple", None))
        self.assertEqual(parse_command("list"), ("list", None, None))

    def test_parse_unknown_commands(self):
        """Given: Anything else becomes ("unknown", <the original command>, None)"""
        for command in ["buy eggs", "add apple", "add apple pie", "add", "lookup", "remove",
                        "list all", "LIST", ""]:
            with self.subTest(command=command):
                self.assertEqual(parse_command(command), ("unknown", command, None))

    def test_read_commands(self):
        """Given: read_commands parses every command, in order"""
        self.assertEqual(read_commands(["list", "add tea 2", "buy eggs"]),
                         [("list", None, None), ("add", "tea", 2.0), ("unknown", "buy eggs", None)])
        self.assertEqual(read_commands([]), [])


class TestAdd(unittest.TestCase):

    def test_add_new_item(self):
        """Typical: Adding a new item"""
        self.assertEqual(run(["add apple 1.25"]), ["Added apple: $1.25"])

    def test_add_several_items(self):
        """Typical: Adding several items"""
        self.assertEqual(run(["add apple 1.25", "add bread 3.49", "add milk 4.1"]),
                         ["Added apple: $1.25", "Added bread: $3.49", "Added milk: $4.10"])

    def test_add_existing_item_updates_price(self):
        """Typical: Adding an item that's already there changes its price"""
        self.assertEqual(run(["add apple 1.25", "add apple 1.5", "lookup apple"]),
                         ["Added apple: $1.25", "Updated apple: $1.50", "apple: $1.50"])

    def test_add_multi_word_item(self):
        """Typical: The price is the last word, so items can have several words"""
        self.assertEqual(run(["add peanut butter 4.99", "add extra virgin olive oil 12", "lookup peanut butter"]),
                         ["Added peanut butter: $4.99", "Added extra virgin olive oil: $12.00",
                          "peanut butter: $4.99"])

    def test_add_price_formatting(self):
        """Edge case: Prices always print with 2 decimal places"""
        self.assertEqual(run(["add gum 1", "add tea 2.5", "add salt 0.999", "add rice 0"]),
                         ["Added gum: $1.00", "Added tea: $2.50", "Added salt: $1.00", "Added rice: $0.00"])


class TestLookup(unittest.TestCase):

    def test_lookup_found(self):
        """Typical: Looking up items that are there"""
        self.assertEqual(run(["add apple 1.25", "add bread 3", "lookup bread", "lookup apple"])[2:],
                         ["bread: $3.00", "apple: $1.25"])

    def test_lookup_missing(self):
        """Edge case: Looking up an item that isn't there"""
        self.assertEqual(run(["lookup apple"]), ["apple: not in inventory"])
        self.assertEqual(run(["add apple 1", "lookup apples"])[1:], ["apples: not in inventory"])

    def test_lookup_case_sensitive(self):
        """Edge case: Item names are case-sensitive"""
        self.assertEqual(run(["add Apple 2", "lookup apple", "lookup Apple"])[1:],
                         ["apple: not in inventory", "Apple: $2.00"])


class TestRemove(unittest.TestCase):

    def test_remove_found(self):
        """Typical: Removing an item, which is then gone"""
        self.assertEqual(run(["add apple 1.25", "remove apple", "lookup apple"]),
                         ["Added apple: $1.25", "Removed apple", "apple: not in inventory"])

    def test_remove_missing(self):
        """Edge case: Removing an item that isn't there"""
        self.assertEqual(run(["remove milk"]), ["Can't remove milk: not in inventory"])

    def test_remove_twice(self):
        """Edge case: An item can only be removed once"""
        self.assertEqual(run(["add milk 4", "remove milk", "remove milk"])[1:],
                         ["Removed milk", "Can't remove milk: not in inventory"])

    def test_remove_multi_word_item(self):
        """Typical: Removing an item with several words"""
        self.assertEqual(run(["add peanut butter 4.99", "remove peanut butter", "lookup peanut butter"])[1:],
                         ["Removed peanut butter", "peanut butter: not in inventory"])

    def test_remove_then_add_again(self):
        """Typical: A removed item can be added again (as a new item)"""
        self.assertEqual(run(["add tea 2", "remove tea", "add tea 3"])[1:],
                         ["Removed tea", "Added tea: $3.00"])


class TestList(unittest.TestCase):

    def test_list_empty(self):
        """Edge case: Listing an empty inventory"""
        self.assertEqual(run(["list"]), ["Inventory is empty"])

    def test_list_alphabetical(self):
        """Typical: list prints every item in alphabetical order, not the order added"""
        output = run(["add milk 4.1", "add apple 1.25", "add peanut butter 4.99", "add bread 3", "list"])
        self.assertEqual(output[4:], ["apple: $1.25", "bread: $3.00", "milk: $4.10", "peanut butter: $4.99"])

    def test_list_after_updates_and_removes(self):
        """Typical: list shows updated prices and leaves out removed items"""
        output = run(["add milk 4", "add apple 1", "add kiwi 0.5", "add apple 1.1", "remove milk", "list"])
        self.assertEqual(output[5:], ["apple: $1.10", "kiwi: $0.50"])

    def test_list_empty_after_removing_everything(self):
        """Edge case: The inventory can become empty again"""
        self.assertEqual(run(["add tea 2", "remove tea", "list"])[2:], ["Inventory is empty"])

    def test_list_uppercase_first(self):
        """Edge case: Alphabetical order is by character code, so uppercase letters come first"""
        output = run(["add banana 1", "add Apple 2", "add apple 3", "list"])
        self.assertEqual(output[3:], ["Apple: $2.00", "apple: $3.00", "banana: $1.00"])

    def test_list_twice(self):
        """Typical: list doesn't change the inventory"""
        output = run(["add b 2", "add a 1", "list", "list"])
        self.assertEqual(output[2:], ["a: $1.00", "b: $2.00", "a: $1.00", "b: $2.00"])

    def test_list_many_items(self):
        """Stress: 100 items added in scrambled order are listed in order"""
        names = [f"item{i:03d}" for i in range(100)]
        scrambled = [names[(i * 37) % 100] for i in range(100)]
        output = run([f"add {name} {int(name[4:]) + 0.5}" for name in scrambled] + ["list"])
        self.assertEqual(output[100:], [f"{name}: ${int(name[4:]) + 0.5:.2f}" for name in names])


class TestUnknownCommands(unittest.TestCase):

    def test_unknown_command(self):
        """Error case: An unrecognized command prints a message"""
        self.assertEqual(run(["buy eggs"]), ["Unknown command: buy eggs"])

    def test_malformed_commands(self):
        """Error case: Missing or invalid parts print a message"""
        for command in ["add apple", "add apple pie", "add", "lookup", "remove", "list all", "LIST"]:
            with self.subTest(command=command):
                self.assertEqual(run([command]), [f"Unknown command: {command}"])

    def test_simulation_continues(self):
        """Error case: The simulation keeps going after an unknown command"""
        self.assertEqual(run(["add milk", "buy eggs", "add eggs 5.49", "lookup eggs"]),
                         ["Unknown command: add milk", "Unknown command: buy eggs",
                          "Added eggs: $5.49", "eggs: $5.49"])

    def test_malformed_add_changes_nothing(self):
        """Error case: An add with an invalid price doesn't add the item"""
        self.assertEqual(run(["add apple pie", "lookup apple"]),
                         ["Unknown command: add apple pie", "apple: not in inventory"])


class TestSimulation(unittest.TestCase):

    def test_no_commands(self):
        """Edge case: No commands print nothing"""
        self.assertEqual(run([]), [])

    def test_each_simulation_starts_empty(self):
        """Edge case: Each call starts with an empty inventory"""
        run(["add apple 1"])
        self.assertEqual(run(["lookup apple"]), ["apple: not in inventory"])

    def test_readme_example(self):
        """Typical: The example from the README"""
        self.assertEqual(run([
            "add apple 1.25",
            "add peanut butter 4.99",
            "add bread 3",
            "lookup apple",
            "add apple 1.5",
            "remove bread",
            "remove milk",
            "lookup bread",
            "list",
        ]), [
            "Added apple: $1.25",
            "Added peanut butter: $4.99",
            "Added bread: $3.00",
            "apple: $1.25",
            "Updated apple: $1.50",
            "Removed bread",
            "Can't remove milk: not in inventory",
            "bread: not in inventory",
            "apple: $1.50",
            "peanut butter: $4.99",
        ])


if __name__ == "__main__":
    unittest.main()
