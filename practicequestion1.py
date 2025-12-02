# Write a Python program that takes a number as input and prints:
# “Positive” if number > 0
# “Zero” if number == 0
# “Negative” if number < 0
number = float(input("Enter a number: "))
if number > 0:
    print("+")
elif number == 0:
    print("0")
else:
    print("-")