# """
# conditionalstatements.py

# Small examples to demonstrate Python conditional statements for teaching:
# - if, if-else, elif
# - nested conditions
# - logical operators, short-circuiting
# - chained comparisons
# - membership / identity checks
# - ternary (conditional expression)
# - using pass for placeholders

# Run this file to see printed examples.
# """

def simple_if(x):
    # Basic if: executes block only when condition is True
    if x > 0:
        print(f"{x} is positive")


def if_else(x):
    # if-else: choose between two branches
    if x % 2 == 0:
        print(f"{x} is even")
    else:
        print(f"{x} is odd")


def if_elif_else(x):
    # if-elif-else: multiple mutually exclusive branches
    if x < 0:
        print(f"{x} is negative")
    elif x == 0:
        print("zero")
    else:
        print(f"{x} is positive")


def nested_conditions(age, has_permission):
    # Nested: one condition inside another
    if age >= 18:
        if has_permission:
            print("Allowed: adult with permission")
        else:
            print("Not allowed: adult without permission")
    else:
        print("Not allowed: underage")


def chained_and_short_circuit(a, b, c):
    # Chained comparisons and short-circuit behavior
    # Chained: checks a < b <= c
    if a < b <= c:
        print("a < b <= c is True")
    # Short-circuit: in 'and' the right side is not evaluated if left is False
    if a == 0 and (b / a) > 1:  # careful: (b / a) would raise if a == 0
        print("This won't run because a == 0 preventsue to short-circuit")


def membership_and_identity(x, seq):
    # 'in' checks membership; 'is' checks identity
    if x in seq:
        print(f"{x} is in the sequence")
    if seq is seq:  # trivial identity example
        print("seq is itself (identity check)")

def ternary_example(x):
    # Conditional expression (ternary) chooses a value
    sign = "positive" if x > 0 else ("zero" if x == 0 else "negative")
    print(f"{x} is {sign}")


def using_pass(condition):
    # pass: placeholder when a branch must exist syntactically but no action is needed
    if condition:
        pass  # nothing to do yet
    else:
        print("Condition was False, took the else branch")


def grade_example(score):
    # Typical use of chained elif to map ranges to grades
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"
    print(f"Score {score} -> Grade {grade}")


if __name__ == "__main__":
    # Demonstration calls
    simple_if(5)
    simple_if(-2)

    if_else(10)
    if_else(7)

    if_elif_else(-1)
    if_elif_else(0)
    if_elif_else(3)

    nested_conditions(20, True)
    nested_conditions(20, False)
    nested_conditions(15, True)

    chained_and_short_circuit(1, 2, 3)
    # the following demonstrates guarded evaluation; uncomment to see effect:
    # chained_and_short_circuit(0, 2, 3)

    membership_and_identity(3, [1, 2, 3, 4])
    membership_and_identity("a", "abc")

    ternary_example(10)
    ternary_example(0)
    ternary_example(-5)

    using_pass(True)
    using_pass(False)

    grade_example(95)
    grade_example(82)
    grade_example(58)

    # Example: using input (commented out so running this script won't block)
    # user = int(input("Enter a number: "))
    # if user % 2 == 0:
    #     print("You entered an even number")
    # else:
    #     print("You entered an odd number")