# Exercise 03 — User input
#
# Ask for a name, age and country. Combine the values in one sentence.
#
# EXAMPLE INPUT / OUTPUT
#
# Enter your name: Alex
# Enter your age: 28
# Enter your country: Portugal
# Hello Alex! You are 28 years old and live in Portugal.
#
# HINT
#
# input(), f-strings

name: str = input("Enter your name: ")
age: int =input("Enter your age: ")
country: str = input("Enter your country: ")

print(f"Hello {name}! Your are {age} years old and in {country}.")













