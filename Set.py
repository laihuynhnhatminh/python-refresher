"""
Set
"""

my_set = {6, 5, 4, 1, 2, 3, 4, 5}
set_length = len(my_set)

print("Original set:", my_set)
print("Length of set:", set_length)

for item in my_set:
    print(item)

my_set.add(7)
print("Set after adding 7:", my_set)

my_set.remove(1)
print("Set after removing 1:", my_set)

my_set.discard(4)
print("Set after discarding 4:", my_set)

my_set.update({8, 9, 10})
my_set.update([11, 12, 13])
print("Set after updating with {8, 9, 10} and [11, 12, 13]:", my_set)
