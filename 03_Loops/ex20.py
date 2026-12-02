# Exercise 20 — Sum of numbers
#
# Read a positive integer n and sum integers from 1 to n using a loop.
#
# EXAMPLE INPUT / OUTPUT
#
# n: 5
# Sum: 15
#
# HINT
#
# Accumulator

total = 0
given_number = int(input("Choose a number: "))

for number in range(1 ,given_number + 1):
    total += number

print(f"Sum: {total}")