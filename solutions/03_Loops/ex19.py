# Exercise 19 — Multiplication table
#
# Read an integer and display its multiplication table from 1 through 10.
#
# EXAMPLE INPUT / OUTPUT
#
# Number: 4
# 4 x 1 = 4
# ...
# 4 x 10 = 40
#
# HINT
#
# for loop

askNumber = int(input("Insert a number: "))

for number in range(1,11):
    print(f"{askNumber} x {number} = {askNumber*number}")