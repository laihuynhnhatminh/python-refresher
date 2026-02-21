"""
Function
"""

def greet(name: str) -> str:
    return f'Hello, {name}!'

input_name = "Minh"
print(greet(input_name))

def multiply(a: int, b: int) -> int:
    return a * b

result = multiply(3, 4)
print(result)

def print_numbers(n: int) -> None:
    for i in range(1, n + 1):
        print(i)

print_numbers(5)

def user_info(first_name: str, last_name: str, age: int) -> str:
    return {
        "first_name": first_name,
        "last_name": last_name,
        "age": age
    }

info = user_info("Minh", "Nguyen", 30)
print(info)