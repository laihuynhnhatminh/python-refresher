"""
Lists in python
"""
list_of_strings = ["apple", "banana", "cherry"]

for item in list_of_strings:
    print(item)

sliced_list = list_of_strings[1: 3]
length_of_list = len(list_of_strings)

print("Sliced list:", sliced_list)
print("Length of list:", length_of_list)

while list_of_strings:
    print(list_of_strings.pop())

print("List after popping all items:", list_of_strings)

print("=" * 20)

my_list = [1, 2, 3, 4, 5]

print("Original list:", my_list)

# all of the following operations will modify the original list

my_list.append(6)
print("List after appending 6:", my_list)

my_list.insert(0, 0)
print("List after inserting 0 at index 0:", my_list)

my_list.remove(3)
print("List after removing 3:", my_list)

my_list.pop()
print("List after popping the last item:", my_list)

my_list.pop(3)
print("List after popping the item at index 3:", my_list)

my_list.pop(0)
print("List after popping the first item:", my_list)

my_list.reverse()
print("List after reversing:", my_list)

my_list.sort()
print("List after sorting:", my_list)
