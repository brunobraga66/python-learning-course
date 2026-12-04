# Exercise 15 — Grade classifier
#
# Read a score from 0 to 100. Reject invalid scores. Classify 90+ as A, 75+ B, 60+ C, otherwise F.
#
# EXAMPLE INPUT / OUTPUT
#
# Score: 82
# Grade: B
#
# HINT
#
# Order conditions from highest to lowest

score = int(input("What is your score: "))

if not 0 <= score <= 100:
    grade = "Invalid score!"
elif score >= 90:
    grade = "Grade: A"
elif score >= 75 :
    grade = "Grade: B"
elif score >= 60 :
    grade = "Grade: C"
else :
    grade = "Grade: F"
   
print(grade)