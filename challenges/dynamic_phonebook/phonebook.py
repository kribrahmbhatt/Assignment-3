class Contact:
    """The value stored for each name in the phonebook: an email address and a phone number."""

    def __init__(self, email : str, phone : str):
        self.email = email
        self.phone = phone

    def __str__(self):
        return f"{self.email}, {self.phone}"


class PhonebookNode:
    """A node in the phonebook tree: a name (the key) and its Contact (the value)."""

    def __init__(self, name : str, contact : Contact):
        self.name = name
        self.contact = contact
        self.left = None
        self.right = None


class Phonebook:
    """
    A phonebook that maps names to contacts, stored as a binary search tree (a "tree map").

    This builds on the IntBinarySearchTree challenge, with two differences:
    - Each node stores a KEY (the name) and a VALUE (a Contact), and the tree is ordered
      by the keys only.
    - Keys are strings, compared in lexicographic (dictionary) order with < and >.
      For example, "Chandler Bing" < "Monica Geller" because "C" comes before "M".
      Comparison is case-sensitive: every uppercase letter comes before every lowercase
      letter, so "Ross Geller" < "ross Geller".

    Unlike the IntBinarySearchTree, a phonebook has NO duplicate keys: each name appears
    at most once. Inserting a name that is already in the phonebook replaces its contact.
    Every value in a node's left subtree has a smaller name, and every value in its right
    subtree has a larger name.

    The tree is not balanced. Every public method uses a recursive helper method
    (named _<method>_rec) that takes the current node as a parameter.
    See contains for a complete example.
    """

    def __init__(self):
        self._root = None

    def contains(self, name : str) -> bool:
        """
        check whether a name is in the phonebook

        :param name: the name to look for
        :return: True if the name is in the phonebook, False otherwise
        """
        return self._contains_rec(self._root, name)

    def _contains_rec(self, node : PhonebookNode, name : str) -> bool:
        """
        recursive helper method to check whether a name is in the phonebook

        :param node: the current node in the tree (may be None)
        :param name: the name to look for
        :return: True if the name is in the subtree rooted at node, False otherwise
        """
        # base case 1: empty subtree, so the name is not here
        if node is None:
            return False
        # base case 2: found it
        if name == node.name:
            return True
        # recursive cases: names that come earlier alphabetically are on the left,
        # names that come later are on the right
        if name < node.name:
            return self._contains_rec(node.left, name)
        return self._contains_rec(node.right, name)

    def __contains__(self, name : str) -> bool:
        """
        allows the 'in' operator, e.g. "Chandler Bing" in phonebook
        """
        return self.contains(name)

    def insert(self, name : str, email : str, phone : str):
        """
        add a contact to the phonebook
        If the name is already in the phonebook, its contact is REPLACED with the new
        email and phone (no duplicate names are added).

        :param name: the name (key) of the contact
        :param email: the contact's email address
        :param phone: the contact's phone number

        Hint: like delete in the BST challenge, the helper can return the root of the
        subtree it was given, e.g. node.left = self._insert_rec(node.left, name, contact).
        Then inserting into an empty phonebook is just another base case.
        """
        raise NotImplementedError("TODO: implement this method")

    def _insert_rec(self, node : PhonebookNode, name : str, contact : Contact) -> PhonebookNode:
        """
        recursive helper method to add or replace a contact

        :param node: the current node in the tree (may be None)
        :param name: the name (key) of the contact
        :param contact: the Contact to store for the name
        :return: the root of the subtree after the insertion

        Hint: there are two base cases (an empty subtree, where the new node goes, and
        finding the name already in the tree) and two recursive cases (go left or right).
        """
        raise NotImplementedError("TODO: implement this method")

    def lookup(self, name : str) -> Contact:
        """
        look up the contact for a name

        :param name: the name to look up
        :return: the Contact stored for the name, or None if the name is not in the phonebook

        Hint: this is very similar to contains, but returns the value instead of True/False.
        """
        raise NotImplementedError("TODO: implement this method")

    def _lookup_rec(self, node : PhonebookNode, name : str) -> Contact:
        """
        recursive helper method to look up the contact for a name

        :param node: the current node in the tree (may be None)
        :param name: the name to look up
        :return: the Contact for the name in the subtree rooted at node, or None if not found
        """
        raise NotImplementedError("TODO: implement this method")

    def delete(self, name : str):
        """
        remove a name (and its contact) from the phonebook
        If the name is not in the phonebook, nothing changes (no error is raised).

        :param name: the name to remove

        Hint: this works like delete in the BST challenge. The helper returns the root of
        the subtree after the deletion, so you can write
        self._root = self._delete_rec(self._root, name).
        """
        raise NotImplementedError("TODO: implement this method")

    def _delete_rec(self, node : PhonebookNode, name : str) -> PhonebookNode:
        """
        recursive helper method to remove a name from the phonebook

        :param node: the current node in the tree (may be None)
        :param name: the name to remove
        :return: the root of the subtree after the deletion

        When you find the node to delete, there are three cases:
        1. no children: the subtree becomes empty (return None)
        2. one child: that child takes the node's place (return the child)
        3. two children: copy the name AND contact of its IN-ORDER PREDECESSOR (the node
           with the largest name in its left subtree; see _max_node_rec) into the node,
           then delete the predecessor's name from the left subtree.

        Hint: remember to copy both the key (name) and the value (contact).
        """
        raise NotImplementedError("TODO: implement this method")

    def _max_node_rec(self, node : PhonebookNode) -> PhonebookNode:
        """
        recursive helper method to find the node with the largest name in a non-empty subtree

        :param node: the root of a non-empty subtree
        :return: the node with the largest name (the rightmost node)
        """
        raise NotImplementedError("TODO: implement this method")

    def print_in_order(self):
        """
        print every contact in alphabetical order by name, one per line, in the format
        Name: email, phone
        For example:
        Chandler Bing: chandler.bing@example.com, 555-0101
        Monica Geller: monica.geller@example.com, 555-0102
        An empty phonebook prints nothing.

        Hint: printing a Contact with print(..., contact) or f"{contact}" uses Contact.__str__.
        """
        raise NotImplementedError("TODO: implement this method")

    def _print_in_order_rec(self, node : PhonebookNode):
        """
        recursive helper method to print the contacts in a subtree in alphabetical order

        :param node: the current node in the tree (may be None)
        """
        raise NotImplementedError("TODO: implement this method")

    def __len__(self) -> int:
        """
        the number of contacts in the phonebook; allows len(phonebook)

        :return: the number of names in the phonebook
        """
        raise NotImplementedError("TODO: implement this method")

    def _len_rec(self, node : PhonebookNode) -> int:
        """
        recursive helper method to count the contacts in a subtree

        :param node: the current node in the tree (may be None)
        :return: the number of nodes in the subtree rooted at node

        Hint: count this node, plus everything in its left and right subtrees.
        """
        raise NotImplementedError("TODO: implement this method")


if __name__ == "__main__":
    phonebook = Phonebook()
    phonebook.insert("Monica Geller", "monica.geller@example.com", "555-0102")
    phonebook.insert("Chandler Bing", "chandler.bing@example.com", "555-0101")
    phonebook.insert("Frasier Crane", "frasier.crane@example.com", "555-0110")
    phonebook.insert("Elaine Benes", "elaine.benes@example.com", "555-0120")
    phonebook.insert("Niles Crane", "niles.crane@example.com", "555-0111")

    print(f"The phonebook has {len(phonebook)} contacts:")
    phonebook.print_in_order()

    print()
    print("Is Frasier in the phonebook?", "Frasier Crane" in phonebook)
    print("Frasier's contact:", phonebook.lookup("Frasier Crane"))
    print("Is Kramer in the phonebook?", "Cosmo Kramer" in phonebook)
    print("Kramer's contact:", phonebook.lookup("Cosmo Kramer"))

    print()
    print("Chandler gets a new phone number, and Elaine is removed:")
    phonebook.insert("Chandler Bing", "chandler.bing@example.com", "555-0199")
    phonebook.delete("Elaine Benes")
    phonebook.print_in_order()
