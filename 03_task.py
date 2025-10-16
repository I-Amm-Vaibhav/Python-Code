# For checking if the number is odd or even
# num = int(input("Enter the number to check\n"))
# if num%2 == 0:
#     print(f"{num} is an even number")
# else:
#     print(f"{num} is an odd number")


# Pizza price problem
# print("Welcome to Python Pizza Store")
# pizza_size = input("What size pizza do you want? S, M, or L: ")
# pepporoni = input("Do you want pepporoni on your pizza? Y or N: ")
# ext_cheese = input("Do you want extra cheese on your pizza? Y or N: ")

# price = 0
# if pizza_size == "S":
#     price += 15
#     if pepporoni == "Y":
#         price += 2
#     if ext_cheese == "Y":
#         price += 1
# elif pizza_size == "M":
#     price += 20
#     if pepporoni == "Y":
#         price += 3
#     if ext_cheese == "Y":
#         price += 1
# elif pizza_size == "L":
#     price += 25
#     if pepporoni == "Y":
#         price += 3
#     if ext_cheese == "Y":
#         price += 1
# else:
#     print("Wrong input size")

# print(f"The final price of your pizza is ${price}")




#Treaure Problem
print('''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/________
*******************************************************************************
''')
print("Welcome to the treasure island.\n Your mission is to find the treasure.")
print("You are at the cross road where do you want to go?")
direction = input('Type "left" or "right": ').lower()
if direction == "left":
    print("Do you want to swim across the lake or not?")
    swim_or_not = input('Type "swim" or "wait": ').lower()
    if swim_or_not == "wait":
        print("You have reached the final destination choose which door to open ")
        door = input('Type "Red" or "Blue" or "Yellow": ').lower()
        if door == "red":
            print("Burned by fire.\n Game Over")
        elif door == "blue":
            print("Eaten by beasts.\n Game Over")
        elif door == "yellow":
            print("You win!")
    else:
        print("Attacked by trout.\n Game Over")
else:
    print("Fall into a hole.\n Game Over")
