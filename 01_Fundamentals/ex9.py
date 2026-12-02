# Exercise 09 — Industrial production calculator
#
# Read machine name, cycle time in seconds and available production hours. Calculate whole parts per hour and total whole parts, assuming continuous production.
#
# EXAMPLE INPUT / OUTPUT
#
# Machine: Machine A
# Cycle time: 45
# Production hours: 8
# Parts per hour: 80
# Total parts produced: 640
#
# HINT
#
# 3600 seconds per hour; round down each capacity independently

machine_Name = input("Machine: ")
cycle_Time = int(input("Cycle time: "))
production_Hours = int(input("Production hours: "))

hour_Production = 3600 // cycle_Time
total_Production = (production_Hours *3600 )// cycle_Time


print(f"Machine name: {machine_Name}\n"f"Parts per hour: {hour_Production}\n"f"Total parts produced: {total_Production}")

