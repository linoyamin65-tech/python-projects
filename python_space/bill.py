print("--- Bill Splitter ---")

# Ask for the bill details
total_bill = float(input("Enter the total bill amount: "))
people = int(input("How many people are splitting it? "))

# Calculate each person's share
each_person = total_bill / people

# Show the result rounded to 2 decimal places
print("Each person should pay:", round(each_person, 2))

