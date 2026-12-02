# Exercise 09 — Industrial production calculator
# Calculate the production capacity of an automated machine using its cycle time and available production hours.
# 
# Expected output:
# Machine name: Machine A
# Cycle time (seconds): 45
# Production hours: 8
# 
# Machine: Machine A
# Parts per hour: 80
# Total parts produced: 640


machine_Name = input("Machine: ")
cycle_Time = int(input("Cycle time: "))
production_Hours = int(input("Production hours: "))

hour_Production = 3600 // cycle_Time
total_Production = (production_Hours *3600 )// cycle_Time


print(f"Machine name: {machine_Name}\n"f"Parts per hour: {hour_Production}\n"f"Total parts produced: {total_Production}")

