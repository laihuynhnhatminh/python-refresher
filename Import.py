import calculate_grade
from os import path
from random import choice

grades = {
    "Math": 85,
    "Science": 90,
    "History": 78,
    "English": 92,
    "Art": 88
}

fruits = ['apple', 'banana', 'cherry', 'date', 'elderberry']

calculate_grade.calculate_average_grade(grades)
print("Current file path:", path.abspath(__file__))
print("Random fruit:", choice(fruits))