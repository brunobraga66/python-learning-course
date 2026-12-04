# Exercise 14 — Largest of three
#
# Read three numbers and display the largest, including ties.
#
# EXAMPLE INPUT / OUTPUT
#
# Numbers: 8, 12, 12
# Largest: 12
#
# HINT
#
# Comparisons and Boolean logic

n1 = int(input("Insert first number: ")) 
n2 = int(input("Insert second number: "))
n3 = int(input("Insert third number: ")) 

largest = n3

if n1 > n2 and n1 > n3:
    largest = n1
elif n2 > n3 :
    largest = n2

print(f"Largest: {largest}")
