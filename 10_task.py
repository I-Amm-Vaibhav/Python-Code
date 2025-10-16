# #Code to convert name to title case
# def format_name(fname, lname):
#     full_name = fname + " " + lname
#     return full_name.title()

# print(format_name("AngeLa", "YU"))

# #Leap year program and using Docstrings below for description of the function
# def learYearorNot(year):
#     """This program checks whether an year is leap year or not"""
#     if(year%4==0 and year%100!=0) or (year%400==0):
#         return True
#     return False

# print(learYearorNot(2000))


#Calculator program

def add(n1, n2):
    return n1 + n2

def sub(n1, n2):
    return n1 - n2

def mul(n1, n2):
    return n1 * n2

def div(n1, n2):
    if(n2==0):
        return "Cannot Divide by zero"
    return n1 / n2

value1 = 0
value2 = 0
symbol = ""
continue_with_result = "n"

while True:
    if(continue_with_result=="n"):
        value1 = int(input("Enter the first number: "))
    print("+\n-\n*\n/")
    symbol = input("Pick an operation: ")
    value2 = int(input("Enter the second number: "))
    result = 0
    if(symbol=="+"):
        result = add(value1, value2)
    elif(symbol=="-"):
        result = sub(value1, value2)
    elif(symbol=="*"):
        result = mul(value1, value2)
    elif(symbol=="/"):
        result = div(value1, value2)
    print(f"{value1} {symbol} {value2} = {result}")
    continue_with_result = input(f"Enter 'y' if you want to continue calculating with {result} or type 'n' to start new calculation: ").lower()
    value1 = result