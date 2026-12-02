# Exercise 22 — Production counter
#
# Read parts produced each hour for eight hours. Report total and average.
#
# EXAMPLE INPUT / OUTPUT
#
# Hourly parts: 80, 75, 80, 70, 80, 80, 75, 80
# Total: 620
# Average: 77.5
#
# HINT
#
# Loop and accumulator

PRODUCTION_HOURS: int = 8

total: int = 0

# Ask for hourly production
for hour in range(1, PRODUCTION_HOURS + 1):
    parts: int = int(input(f"Parts produced in hour {hour}: "))
    total += parts

# Calculate average production
average: float = total / PRODUCTION_HOURS

print(f"Total: {total}\n"
      f"Average: {average:.1f}")