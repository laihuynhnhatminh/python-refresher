"""
Import Modules
"""

def calculate_average_grade(grades: dict) -> None:
    if not grades:
        print("No grades available to calculate average.")
        return

    total = sum(grades.values())
    count = len(grades)
    average = round(total / count, 2)
    print("Average grade:", average)
    print("Total grade:", total)