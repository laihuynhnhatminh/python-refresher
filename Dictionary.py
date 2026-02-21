"""
Dictionary
"""

my_dict = {
    'name': 'Alice',
    'age': 30,
    'city': 'New York'
}

print("Original dictionary:", my_dict)
print("Length of dictionary:", len(my_dict))

for key, value in my_dict.items():
    print(f"{key}: {value}")

my_dict_2 = my_dict
new_dict = my_dict.copy()
new_dict['country'] = 'USA'
my_dict_2['age'] = 31

print("New dictionary after adding 'country':", new_dict)
print("Original dictionary after modifying 'age' through my_dict_2:", my_dict)

my_dict.pop('city')
print("Original dictionary after popping 'city':", my_dict)

my_dict.update({'name': 'Bob', 'hobby': 'painting'})
print("Original dictionary after updating with new name and hobby:", my_dict)

my_dict.setdefault('age', 25)
print("Original dictionary after setdefault for 'age':", my_dict)