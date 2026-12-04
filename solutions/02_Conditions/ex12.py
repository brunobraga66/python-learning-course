# Exercise 12 — Even or odd
#
# Read an integer and report whether it is even or odd.
#
# EXAMPLE INPUT / OUTPUT
#
# Number: 7
# Odd
#
# HINT
#
# % and if/else

number = int(input("Choose a number: "))

if number % 2 == 0:
    output: str = "Even"
else:
    output: str ="Odd"

print(output)