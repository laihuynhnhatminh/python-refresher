"""
User input
"""

days_in_week = 7
days_until_birthday = int(input("Enter the number of days until your birthday: "))

if days_until_birthday < days_in_week:
    print("Your birthday is coming up soon!")
else:
    weeks_until_birthday = round(days_until_birthday / days_in_week)
    print(f"Your birthday is in {weeks_until_birthday} weeks.")