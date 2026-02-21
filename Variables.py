"""
Variables
"""

wallet = 50

item_price = 15
tax = 0.03

total_price = item_price + (item_price * tax)

money_left = wallet - total_price

print("Total price:", total_price)
print("Money left:", money_left)
