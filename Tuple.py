"""
Tuple
"""

my_tuple = (1, 2, 3)
print("Original tuple:", my_tuple)
print("Length of tuple:", len(my_tuple))

for item in my_tuple:
    print(item)

print("Count of 2 in tuple:", my_tuple.count(2))
print("Index of 3 in tuple:", my_tuple.index(3))
print("Sliced tuple:", my_tuple[1: 3])
print("Tuple after concatenation with (4, 5):", my_tuple + (4, 5))
print("Tuple after repetition 3 times:", my_tuple * 3)
print("accessing element at index 0:", my_tuple[0])


print("Unchanged tuple after all operations:", my_tuple)