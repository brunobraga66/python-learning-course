# Exercise 07 — Salary calculator
# Ask the user for their hourly rate, hours worked and tax percentage. Calculate their gross salary, deductions and net salary.
# 
# Expected output:
# Hourly rate: 15
# Hours worked: 160
# Tax percentage: 20
# 
# Gross salary: 2400.00 EUR
# Deductions: 480.00 EUR
# Net salary: 1920.00 EUR

hourRate = float(input("Hourly rate: "))
workedHours = float(input("Hours worked: "))
tax = float(input("Tax percentage: "))

gross : float = hourRate * workedHours
deductions : float = gross * tax * 0.01
net : float = gross - deductions

print(f"Gross salary: {gross} EUR")
print(f"Deductions: {deductions} EUR")
print(f"Net salary: {net} EUR")