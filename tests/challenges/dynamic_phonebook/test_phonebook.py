import unittest
from io import StringIO
from contextlib import redirect_stdout
from challenges.dynamic_phonebook.phonebook import Phonebook, PhonebookNode, Contact


# (name, email, phone) for some 90s sitcom characters
FRIENDS = [
    ("Monica Geller", "monica.geller@example.com", "555-0102"),
    ("Chandler Bing", "chandler.bing@example.com", "555-0101"),
    ("Ross Geller", "ross.geller@example.com", "555-0103"),
    ("Rachel Green", "rachel.green@example.com", "555-0104"),
    ("Joey Tribbiani", "joey.tribbiani@example.com", "555-0105"),
    ("Phoebe Buffay", "phoebe.buffay@example.com", "555-0106"),
]
SEINFELD = [
    ("Elaine Benes", "elaine.benes@example.com", "555-0120"),
    ("George Costanza", "george.costanza@example.com", "555-0121"),
    ("Cosmo Kramer", "cosmo.kramer@example.com", "555-0122"),
]
FRASIER = [
    ("Frasier Crane", "frasier.crane@example.com", "555-0110"),
    ("Niles Crane", "niles.crane@example.com", "555-0111"),
    ("Daphne Moon", "daphne.moon@example.com", "555-0112"),
    ("Martin Crane", "martin.crane@example.com", "555-0113"),
    ("Roz Doyle", "roz.doyle@example.com", "555-0114"),
]


def build(entries):
    """Builds a phonebook by inserting (name, email, phone) entries in order."""
    phonebook = Phonebook()
    for name, email, phone in entries:
        phonebook.insert(name, email, phone)
    return phonebook


def printed(phonebook):
    """Returns what phonebook.print_in_order() prints."""
    captured = StringIO()
    with redirect_stdout(captured):
        phonebook.print_in_order()
    return captured.getvalue()


def expected_listing(entries):
    """The expected print_in_order output for a list of (name, email, phone) entries."""
    return "".join(f"{name}: {email}, {phone}\n" for name, email, phone in sorted(entries))


class TestContains(unittest.TestCase):
    """contains is given as a worked example; these tests should pass from the start."""

    def test_contains_empty(self):
        """Edge case: an empty phonebook contains nothing"""
        self.assertFalse(Phonebook().contains("Chandler Bing"))

    def test_contains_manual_tree(self):
        """Typical: contains works on a tree built by hand"""
        phonebook = Phonebook()
        phonebook._root = PhonebookNode("Monica Geller", Contact("monica.geller@example.com", "555-0102"))
        phonebook._root.left = PhonebookNode("Chandler Bing", Contact("chandler.bing@example.com", "555-0101"))
        phonebook._root.right = PhonebookNode("Ross Geller", Contact("ross.geller@example.com", "555-0103"))
        self.assertTrue(phonebook.contains("Chandler Bing"))
        self.assertTrue("Ross Geller" in phonebook)
        self.assertFalse(phonebook.contains("Rachel Green"))
        self.assertFalse("Janice Hosenstein" in phonebook)


class TestInsert(unittest.TestCase):

    def test_insert_into_empty(self):
        """Typical: the first contact becomes the root"""
        phonebook = build([FRASIER[0]])
        self.assertEqual(phonebook._root.name, "Frasier Crane")
        self.assertEqual(phonebook._root.contact.email, "frasier.crane@example.com")
        self.assertEqual(phonebook._root.contact.phone, "555-0110")

    def test_insert_alphabetical_placement(self):
        """Typical: earlier names go left, later names go right"""
        phonebook = build(FRIENDS[:3])  # Monica, then Chandler, then Ross
        self.assertEqual(phonebook._root.name, "Monica Geller")
        self.assertEqual(phonebook._root.left.name, "Chandler Bing")
        self.assertEqual(phonebook._root.right.name, "Ross Geller")

    def test_insert_stores_contact_objects(self):
        """Typical: the value stored in each node is a Contact"""
        phonebook = build(SEINFELD)
        self.assertIsInstance(phonebook._root.contact, Contact)

    def test_insert_same_last_name(self):
        """Edge case: names are compared as whole strings, not by last name"""
        phonebook = build(FRASIER)  # Frasier, Niles, Daphne, Martin, Roz
        self.assertEqual(phonebook._root.name, "Frasier Crane")
        self.assertEqual(phonebook._root.left.name, "Daphne Moon")
        self.assertEqual(phonebook._root.right.name, "Niles Crane")
        self.assertEqual(phonebook._root.right.left.name, "Martin Crane")
        self.assertEqual(phonebook._root.right.right.name, "Roz Doyle")

    def test_insert_existing_name_replaces_contact(self):
        """Edge case: inserting an existing name replaces its contact instead of adding a duplicate"""
        phonebook = build(FRIENDS)
        phonebook.insert("Chandler Bing", "ms.chanandler.bong@example.com", "555-0199")
        contact = phonebook.lookup("Chandler Bing")
        self.assertEqual(contact.email, "ms.chanandler.bong@example.com")
        self.assertEqual(contact.phone, "555-0199")
        self.assertEqual(len(phonebook), len(FRIENDS))

    def test_insert_existing_root_replaces_contact(self):
        """Edge case: replacing the root's contact keeps the root in place"""
        phonebook = build(FRIENDS)
        phonebook.insert("Monica Geller", "monica.geller-bing@example.com", "555-0198")
        self.assertEqual(phonebook._root.name, "Monica Geller")
        self.assertEqual(phonebook._root.contact.email, "monica.geller-bing@example.com")
        self.assertEqual(len(phonebook), len(FRIENDS))

    def test_insert_sorted_names_chain(self):
        """Edge case: names inserted in alphabetical order form a chain to the right"""
        phonebook = build(sorted(SEINFELD))  # Cosmo, Elaine, George
        self.assertEqual(phonebook._root.name, "Cosmo Kramer")
        self.assertIsNone(phonebook._root.left)
        self.assertEqual(phonebook._root.right.name, "Elaine Benes")
        self.assertEqual(phonebook._root.right.right.name, "George Costanza")


class TestLookup(unittest.TestCase):

    def test_lookup_every_contact(self):
        """Typical: every inserted contact can be looked up with the right email and phone"""
        entries = FRIENDS + SEINFELD + FRASIER
        phonebook = build(entries)
        for name, email, phone in entries:
            contact = phonebook.lookup(name)
            self.assertIsNotNone(contact, name)
            self.assertEqual(contact.email, email)
            self.assertEqual(contact.phone, phone)

    def test_lookup_missing_name(self):
        """Typical: looking up a name that is not in the phonebook returns None"""
        phonebook = build(FRIENDS)
        self.assertIsNone(phonebook.lookup("Gunther"))
        self.assertIsNone(phonebook.lookup("Aaron"))   # earlier than every name
        self.assertIsNone(phonebook.lookup("Zelda"))   # later than every name

    def test_lookup_empty(self):
        """Edge case: looking up in an empty phonebook returns None"""
        self.assertIsNone(Phonebook().lookup("Frasier Crane"))

    def test_lookup_is_case_sensitive(self):
        """Edge case: names are case-sensitive"""
        phonebook = build(FRIENDS)
        self.assertIsNone(phonebook.lookup("ross geller"))
        self.assertIsNotNone(phonebook.lookup("Ross Geller"))

    def test_lookup_partial_name(self):
        """Edge case: only the exact name matches"""
        phonebook = build(FRASIER)
        self.assertIsNone(phonebook.lookup("Frasier"))
        self.assertIsNone(phonebook.lookup("Frasier Crane "))


class TestDelete(unittest.TestCase):

    def test_delete_leaf(self):
        """Typical: delete a contact with no children"""
        phonebook = build(FRIENDS[:3])
        phonebook.delete("Chandler Bing")
        self.assertFalse("Chandler Bing" in phonebook)
        self.assertIsNone(phonebook._root.left)
        self.assertEqual(len(phonebook), 2)

    def test_delete_one_child(self):
        """Typical: delete a contact with one child; the child takes its place"""
        phonebook = build(FRASIER)  # Niles has children Martin and Roz; Daphne has none
        phonebook.delete("Roz Doyle")
        phonebook.delete("Niles Crane")  # now has only Martin
        self.assertEqual(phonebook._root.right.name, "Martin Crane")
        self.assertIsNone(phonebook.lookup("Niles Crane"))
        self.assertEqual(phonebook.lookup("Martin Crane").phone, "555-0113")

    def test_delete_two_children(self):
        """Typical: delete a contact with two children; its in-order predecessor takes its place"""
        phonebook = build(FRASIER)
        phonebook.delete("Niles Crane")  # predecessor is Martin Crane
        self.assertEqual(phonebook._root.right.name, "Martin Crane")
        self.assertEqual(phonebook._root.right.contact.email, "martin.crane@example.com")
        self.assertEqual(phonebook._root.right.right.name, "Roz Doyle")
        self.assertIsNone(phonebook._root.right.left)

    def test_delete_root(self):
        """Typical: delete the root; the predecessor's name AND contact move up"""
        phonebook = build(FRIENDS)
        phonebook.delete("Monica Geller")  # predecessor is Joey Tribbiani
        self.assertEqual(phonebook._root.name, "Joey Tribbiani")
        self.assertEqual(phonebook._root.contact.phone, "555-0105")
        self.assertIsNone(phonebook.lookup("Monica Geller"))
        remaining = [entry for entry in FRIENDS if entry[0] != "Monica Geller"]
        self.assertEqual(printed(phonebook), expected_listing(remaining))

    def test_delete_only_contact(self):
        """Edge case: deleting the only contact leaves an empty phonebook"""
        phonebook = build([SEINFELD[0]])
        phonebook.delete("Elaine Benes")
        self.assertIsNone(phonebook._root)
        self.assertEqual(len(phonebook), 0)

    def test_delete_missing_name(self):
        """Edge case: deleting a name that is not in the phonebook changes nothing"""
        phonebook = build(SEINFELD)
        phonebook.delete("Newman")
        self.assertEqual(len(phonebook), len(SEINFELD))
        self.assertEqual(printed(phonebook), expected_listing(SEINFELD))

    def test_delete_empty(self):
        """Edge case: deleting from an empty phonebook does nothing"""
        phonebook = Phonebook()
        phonebook.delete("Frasier Crane")
        self.assertIsNone(phonebook._root)

    def test_delete_everyone(self):
        """Typical: delete every contact one at a time"""
        entries = FRIENDS + SEINFELD + FRASIER
        phonebook = build(entries)
        for i, (name, _, _) in enumerate(entries):
            phonebook.delete(name)
            self.assertFalse(name in phonebook)
            self.assertEqual(len(phonebook), len(entries) - i - 1)
            self.assertEqual(printed(phonebook), expected_listing(entries[i + 1:]))


class TestPrintInOrder(unittest.TestCase):

    def test_print_alphabetical(self):
        """Typical: contacts are printed in alphabetical order by name"""
        phonebook = build(FRIENDS)
        expected = (
            "Chandler Bing: chandler.bing@example.com, 555-0101\n"
            "Joey Tribbiani: joey.tribbiani@example.com, 555-0105\n"
            "Monica Geller: monica.geller@example.com, 555-0102\n"
            "Phoebe Buffay: phoebe.buffay@example.com, 555-0106\n"
            "Rachel Green: rachel.green@example.com, 555-0104\n"
            "Ross Geller: ross.geller@example.com, 555-0103\n"
        )
        self.assertEqual(printed(phonebook), expected)

    def test_print_three_shows(self):
        """Typical: a larger phonebook is printed in alphabetical order"""
        entries = FRASIER + SEINFELD + FRIENDS
        self.assertEqual(printed(build(entries)), expected_listing(entries))

    def test_print_empty(self):
        """Edge case: an empty phonebook prints nothing"""
        self.assertEqual(printed(Phonebook()), "")

    def test_print_case_sensitive_order(self):
        """Edge case: uppercase letters come before lowercase letters"""
        phonebook = build([("ross Geller", "ross.lowercase@example.com", "555-0108"),
                           ("Ross Geller", "ross.geller@example.com", "555-0103")])
        expected = (
            "Ross Geller: ross.geller@example.com, 555-0103\n"
            "ross Geller: ross.lowercase@example.com, 555-0108\n"
        )
        self.assertEqual(printed(phonebook), expected)

    def test_print_after_replace(self):
        """Typical: a replaced contact is printed with its new details"""
        phonebook = build(SEINFELD)
        phonebook.insert("George Costanza", "art.vandelay@example.com", "555-0123")
        self.assertIn("George Costanza: art.vandelay@example.com, 555-0123\n", printed(phonebook))
        self.assertNotIn("george.costanza@example.com", printed(phonebook))


class TestLen(unittest.TestCase):

    def test_len_empty(self):
        """Edge case: an empty phonebook has length 0"""
        self.assertEqual(len(Phonebook()), 0)

    def test_len_after_inserts(self):
        """Typical: length counts every contact"""
        self.assertEqual(len(build(FRIENDS)), 6)
        self.assertEqual(len(build(FRIENDS + SEINFELD + FRASIER)), 14)

    def test_len_ignores_replacements(self):
        """Edge case: replacing a contact does not change the length"""
        phonebook = build(FRASIER)
        for name, _, _ in FRASIER:
            phonebook.insert(name, "new@example.com", "555-0100")
        self.assertEqual(len(phonebook), len(FRASIER))

    def test_len_after_deletes(self):
        """Typical: deleting reduces the length; deleting a missing name does not"""
        phonebook = build(SEINFELD)
        phonebook.delete("Cosmo Kramer")
        self.assertEqual(len(phonebook), 2)
        phonebook.delete("Cosmo Kramer")
        self.assertEqual(len(phonebook), 2)


if __name__ == "__main__":
    unittest.main()
