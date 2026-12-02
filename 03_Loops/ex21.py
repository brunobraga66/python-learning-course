# Exercise 21 — Password attempts
#
# Allow at most three attempts to enter a fixed practice password. Stop early when correct.
#
# EXAMPLE INPUT / OUTPUT
#
# Attempt: wrong
# Attempt: python123
# Access granted
#
# HINT
#
# while, break; use a dummy password

AUTH: str = "python123"
access_granted: bool = False
attemps: int = 0

while access_granted == False and attemps < 3:
    password: str = input("Enter your password: ")

    if password != AUTH :
        attemps += 1
        print("Wrong password !")
    else: 
        access_granted = True
        print("Access granted")

if attemps >= 3 :
    print("Access denied. Maximum attempts reached.")                 