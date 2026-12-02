# Exercise 16 — Robot position check
#
# Given a measured X coordinate and target X, report whether absolute error is within 2 mm inclusive.
#
# EXAMPLE INPUT / OUTPUT
#
# Measured X: 101.5
# Target X: 100
# Within tolerance: True
#
# HINT
#
# abs(), <=

TOLERANCE :float = 2.0

in_Range = False

target = float(input("Target: "))
measured = float(input("Measured: "))


# Check if the measured is whitin tolerance of the target
in_Range :bool = abs(measured - target) <= TOLERANCE

print(f"Whitin tolerance: {in_Range}") 



