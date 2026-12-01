# 1. print output to the screen
print ("Welcome to python!")
# 2. Variables and inputs
name = input("What is your name? ")
print(f" Hello, {name}! lets do some quick math. ")
# 3. Defining a function
def add_numbers ( num1, num2):
   return num1 + num2
# 4. conditonals and loops 
while true:
   choice = input(" Do you want to add two words?(Yes/no):").lower() 

    a = fl oat(input(" Enter the first number: "))
     b = float(input(" Enter the second number: "))
     result = add_numbers (a , b)
     print(f" The sum is :{result}")
  elif choice == "no":
      print(" Goodbye!")
      break
 else :
      print("Please type 'yes' or 'no'.")

