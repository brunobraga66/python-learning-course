# Exercise 07 — Salary calculator
#
# Read hourly rate, hours worked and tax percentage. Calculate gross salary, deductions and net salary. This is simplified payroll.
#
# EXAMPLE INPUT / OUTPUT
#
# Hourly rate: 15
# Hours worked: 160
# Tax percentage: 20
# Gross salary: 2400.00 EUR
# Deductions: 480.00 EUR
# Net salary: 1920.00 EUR
#
# HINT
#
# float(); format with :.2f; tax fraction = percentage / 100

hourRate = float(input("Hourly rate: "))
workedHours = float(input("Hours worked: "))
tax = float(input("Tax percentage: "))

gross : float = hourRate * workedHours
deductions : float = gross * tax * 0.01
net : float = gross - deductions

print(f"Gross salary: {gross} EUR")
print(f"Deductions: {deductions} EUR")
print(f"Net salary: {net} EUR")