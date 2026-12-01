 # Exercise 2 shopping cart
item = input("What is the item you would like to buy?: ")
price = float(input ("What is the price?: "))
quantity = int(input("How many do you want?: "))
total = price * quantity
print (f"You have bought {quantity} * {item}/s")
print (f"your total is: ${total}")
