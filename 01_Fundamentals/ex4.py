# Exercise 04 — Basic calculator
# Ask the user for two numbers and calculate their addition, subtraction, multiplication and division.
# 
# Expected output:
# Enter first number: 20
# Enter second number: 5
# 
# Addition: 25
# Subtraction: 15
# Multiplication: 100
# Division: 4.0

first_number = float(input("Enter first number: "))
second_number = float(input("Enter second number: "))

print (f"Addition: {first_number + second_number}")
print (f"Subtraction: {first_number - second_number}")
print (f"Multiplication: {first_number * second_number}")
print (f"Division: {first_number / second_number}")