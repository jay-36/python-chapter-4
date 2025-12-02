from collections import deque

def h(title):
    print("\n" + "="*8 + " " + title + " " + "="*8)

def show(label, value):
    print(f"{label!s:30} -> {value!r}")

def main():
    # Creation
    h("Creation")
    empty = []
    numbers = [1, 2, 3]
    mixed = ["x", 2, 3.0, [1, 2]]
    show("empty list", empty)
    show("numbers", numbers)
    show("mixed types", mixed)

    # Indexing and slicing
    h("Indexing & Slicing")
    L = ['a', 'b', 'c', 'd', 'e', 'f']
    show("L", L)
    show("L[0] (first)", L[0])
    show("L[-1] (last)", L[-1])
    show("L[1:4] (slice)", L[1:4])
    show("L[::-1] (reverse)", L[::-1])

    # Basic operations
    h("Basic Operations")
    x = [1, 2, 3]
    y = [4, 5]
    show("x + y (concatenate)", x + y)
    show("x * 2 (repeat)", x * 2)
    show("2 in x (check)", 2 in x)
    show("len(x)", len(x))
    show("sum(x)", sum(x))
    show("max(x)", max(x))
    show("min(x)", min(x))

    # Essential mutating methods
    h("Adding/Removing Items")
    m = [10, 20, 30]
    show("start", m)
    m.append(40)
    show("append(40)", m)
    m.extend([50, 60])
    show("extend([50,60])", m)
    m.remove(20)
    show("remove(20)", m)
    m.pop()
    show("after pop()", m)

    # Sorting and reversing
    h("Sorting & Reversing")
    nums = [3, 1, 4, 1, 5, 9]
    show("original", nums)
    nums.sort()
    show("sorted", nums)
    nums.reverse()
    show("reversed", nums)

    # List comprehensions (very useful)
    h("List Comprehensions")
    squares = [i*i for i in range(6)]
    show("squares", squares)
    evens = [i for i in range(10) if i%2==0]
    show("evens", evens)
    pairs = [(i,j) for i in range(3) for j in range(2)]
    show("pairs", pairs)

    # Iteration
    h("Iteration")
    for i, val in enumerate(['a', 'b', 'c']):
        print(f"  index {i}: {val}")

    # zip - combining lists
    h("zip - Combine Lists")
    names = ["Alice", "Bob", "Cathy"]
    scores = [95, 82, 100]
    for name, score in zip(names, scores):
        print(f"  {name}: {score}")

    # Stacks and queues
    h("Stack (using append/pop)")
    stack = []
    stack.append(1); stack.append(2); stack.append(3)
    show("stack", stack)
    show("pop()", stack.pop())

    h("Queue (using deque)")
    q = deque([10, 20, 30])
    show("queue", q)
    show("popleft()", q.popleft())

    h("Done")
    print("Essential list operations covered!")

if __name__ == "__main__":
    main()
