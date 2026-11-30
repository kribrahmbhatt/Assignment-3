def print_stars_pyramid_iterative(n):
    """
    Prints a pyramid of stars with height n using loops.

    Example:
    For n = 5, the output will be:
    *
    **
    ***
    ****
    *****
    """
    for i in range(1, n + 1):
        print("*" * i)


def print_stars_pyramid_recursive(n):
    """
    Prints a pyramid of stars with height n using recursion.

    Example:
    For n = 5, the output will be:
    *
    **
    ***
    ****
    *****
    """
    raise NotImplementedError("TODO: implement this method")


def _print_stars_pyramid_rec(i, n):
    """
    Recursive helper for print_stars_pyramid_recursive.
    Prints rows i through n of a pyramid with height n.
    """
    raise NotImplementedError("TODO: implement this method")


def _print_repeated_rec(text, count):
    """
    Recursive helper that prints text count times on the current line (no newline).
    Used to print each line of the pyramids.
    """
    raise NotImplementedError("TODO: implement this method")


def print_stars_centerpyramid_iterative(n):
    """
    Prints a pyramid of stars with height n using loops, centered.
    Example:
    For n = 5, the output will be:
        *
       * *
      * * *
     * * * *
    * * * * *
    """
    for i in range(1, n + 1):
        for j in range(0, (n-i) ):
            print(" ", end="")
        for j in range(i):
            print ("* ", end=""  )
        print()  # New line after each row



def print_stars_centerpyramid_recursive(n):
    """
    Prints a pyramid of stars with height n using recursion, centered.
    Example: for n = 5, the output will be:
        *
       * *
      * * *
     * * * *
    * * * * *
    """
    raise NotImplementedError("TODO: implement this method")


def _print_stars_centerpyramid_rec(i, n):
    """
    Recursive helper for print_stars_centerpyramid_recursive.
    Prints rows i through n of a centered pyramid with height n.
    """
    raise NotImplementedError("TODO: implement this method")


if __name__ == "__main__":
    print("Iterative version:")
    print_stars_pyramid_iterative(5)
    print("Recursive version:")
    print_stars_pyramid_recursive(5)
    print("Center Iterative version:")
    print_stars_centerpyramid_iterative(5)
    print("Center Recursive version:")
    print_stars_centerpyramid_recursive(5)