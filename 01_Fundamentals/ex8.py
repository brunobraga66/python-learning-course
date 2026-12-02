# Exercise 08 — Time converter
# Ask the user for a total number of seconds and convert it into hours, minutes and remaining seconds.
# 
# Expected output:
# Enter seconds: 7385
# 
# Hours: 2
# Minutes: 3
# Seconds: 5

total_Seconds = int(input("Enter seconds: "))

hours = total_Seconds // 3600
remainingSeconds = total_Seconds % 3600
minutes = remainingSeconds // 60
seconds = remainingSeconds % 60 

print(f"Hours: {hours:02d}",f"Minutes: {minutes:02d}",f"Seconds: {seconds:02d}")