# Exercise 13 — Number classification
#
# Report whether a number is positive, negative or zero.
#
# EXAMPLE INPUT / OUTPUT
#
# Number: -4
# Negative
#
# HINT
# 
# if / elif / else

number = int(input("Choose a number: "))

if number < 0 :
    output = "Negative"
elif number > 0 :
    output = "Positive"
else :
    output = "Zero"

print(output)