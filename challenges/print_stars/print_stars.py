

def print_stars_iterative(n):
    """ Iterative version of print_stars using a loop """
    for i in range(n):
        print("*", end="")
    print() #print new line


def print_stars_recursive(n):
    """ Recursive version of print_stars """
    raise NotImplementedError("TODO: implement this method")



if __name__ == "__main__":
    print("Iterative version:")
    print_stars_iterative(5)
    print("Recursive version:")
    print_stars_recursive(5)