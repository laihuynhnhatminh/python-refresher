"""
Loop
"""

for i in range(5):
    print("For loop iteration:", i)

for i in range(1, 10, 2):
    print("For loop with step iteration:", i)

my_list = ['a', 'b', 'c', 'd', 'e']

for item in my_list:
    print("For loop item:", item)

while my_list:
    item = my_list.pop()
    print("While loop popped item:", item)

sum = 0
for i in range(1, 6):
    sum += i
print("Sum of numbers from 1 to 5:", sum)