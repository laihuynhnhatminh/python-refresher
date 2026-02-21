"""
String formatting
String interpolation
"""

first_name = "Minh"
last_name = "Nguyen"

sentence = "Hello, {} {}!".format(first_name, last_name)

print("Hello, " + first_name + " " + last_name + "!")  # Concatenation
print(f"Hello, {first_name} {last_name}!")  # f-string formatting
print(sentence)  # Using the format method