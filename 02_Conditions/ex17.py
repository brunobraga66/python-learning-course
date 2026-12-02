# Exercise 17 — Safe division
#
# Read two numbers. If divisor is zero, print an error; otherwise divide.
#
# EXAMPLE INPUT / OUTPUT
#
# Numbers: 10, 0
# Cannot divide by zero
#
# HINT
#
# Check before calculating

n1 = int(input("Choose first number: "))
n2 = int(input("Choose second number: "))

if n2 == 0:
    result = "Cannot divide by zero"
else:
    result = n1 / n2

print(result)
