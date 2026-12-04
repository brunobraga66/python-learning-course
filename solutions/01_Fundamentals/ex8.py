# Exercise 08 — Time converter
#
# Convert a nonnegative integer number of seconds into hours, minutes and remaining seconds.
#
# EXAMPLE INPUT / OUTPUT
#
# Seconds: 7385
# Hours: 2
# Minutes: 3
# Seconds: 5
#
# HINT
#
# // and %

total_Seconds = int(input("Enter seconds: "))

hours = total_Seconds // 3600
remainingSeconds = total_Seconds % 3600
minutes = remainingSeconds // 60
seconds = remainingSeconds % 60 

print(f"Hours: {hours:02d}",f"Minutes: {minutes:02d}",f"Seconds: {seconds:02d}")