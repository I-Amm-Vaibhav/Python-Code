# print(type("Vaibh"))
# print(type(123))
# print(type(12.56))
# print(type(True))

# name = input("What is your name?\n")
# print("Hello " + name)
# length = len(name)
# print("Length of name is " + str(length))

# Arithmetic Operators
# print(12+57)
# print(85-74)
# print(5/3)
# print(5//3)
# print(3**2) 


#Day 2 task
print("Welcome to the tip calculator!")
total_amt = float(input("What was the total bill? $"))
tip = int(input("How much tip would you like to give? 10, 12, or 15? "))
people = int(input("How many people to split the bill? "))
amt_with_tip = total_amt + (total_amt*tip/100)
amt_per_person = round((amt_with_tip/people), 2)
print(f"Each person should pay: ${amt_per_person}")