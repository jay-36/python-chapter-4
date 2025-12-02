def h(title):
    print("\n" + "="*8 + " " + title + " " + "="*8)

def show(label, value):
    print(f"{label!s:30} -> {value!r}")

def main():
    # Creation
    h("Creation")
    empty = ()
    single = (1,)
    numbers = (1, 2, 3)
    mixed = ("x", 2, 3.0, [1, 2])
    show("empty tuple", empty)
    show("single element", single)
    show("numbers", numbers)
    show("mixed types", mixed)

    # Indexing and slicing
    h("Indexing & Slicing")
    T = ('a', 'b', 'c', 'd', 'e', 'f')
    show("T", T)
    show("T[0] (first)", T[0])
    show("T[-1] (last)", T[-1])
    show("T[1:4] (slice)", T[1:4])
    show("T[::-1] (reverse)", T[::-1])

    # Basic operations
    h("Basic Operations")
    x = (1, 2, 3)
    y = (4, 5)
    show("x + y (concatenate)", x + y)
    show("x * 2 (repeat)", x * 2)
    show("2 in x (check)", 2 in x)
    show("len(x)", len(x))
    show("sum(x)", sum(x))
    show("max(x)", max(x))
    show("min(x)", min(x))

    # Tuple methods (limited - only count and index)
    h("Tuple Methods")
    t = (10, 20, 30, 20, 40)
    show("t", t)
    show("t.count(20)", t.count(20))
    show("t.index(30)", t.index(30))

    # Iteration
    h("Iteration")
    for i, val in enumerate(('a', 'b', 'c')):
        print(f"  index {i}: {val}")

    # Unpacking
    h("Unpacking")
    t = (1, 2, 3, 4, 5)
    a, b, c = (1, 2, 3)
    show("a, b, c = (1, 2, 3)", (a, b, c))
    first, *middle, last = t
    show("first, *middle, last", (first, middle, last))

    # zip - combining tuples
    h("zip - Combine Tuples")
    names = ("Alice", "Bob", "Cathy")
    scores = (95, 82, 100)
    for name, score in zip(names, scores):
        print(f"  {name}: {score}")

    # Conversion
    h("Conversion")
    lst = [1, 2, 3, 4]
    t = tuple(lst)
    show("tuple from list", t)
    show("list from tuple", list(t))

    # Tuple comprehensions
    h("Tuple Comprehensions (via generator)")
    squares = tuple(i*i for i in range(6))
    show("squares", squares)
    evens = tuple(i for i in range(10) if i%2==0)
    show("evens", evens)

    # Immutability - tuples cannot be modified
    h("Immutability")
    t = (1, 2, 3)
    show("original tuple", t)
    print("  Tuples are immutable - you cannot add, remove, or modify elements!")
    print("  But if tuple contains a list, the list can be modified:")
    t2 = (1, [2, 3], 4)
    show("tuple with list", t2)
    t2[1].append(99)
    show("after modifying list inside", t2)

    # Named tuples alternative mention
    h("Tuple Uses")
    print("  1. Return multiple values from functions")
    print("  2. Use as dictionary keys (immutable)")
    print("  3. Protect data from accidental modification")
    print("  4. Slightly more efficient than lists for fixed data")

    h("Done")
    print("Essential tuple operations covered!")

if __name__ == "__main__":
    main()
