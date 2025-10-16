import random

# Heads or tail program
# head_tail = int(random.random() * 2)
# if head_tail == 0:
#     print("Heads")
# else:
#     print("Tails")


# # Who pays the bill program
# friends = ["Alice", "Bob", "Charlie", "David", "Emanueal"]
# no_of_friends = len(friends)
# bill_index = int(random.random() * no_of_friends)
# print(friends[bill_index])


# Rock Paper Scissors Game with computer
rps = ["Rock", "Paper", "Scissors"]
comp_choice = int(random.random() * 3)
user_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper, 2 for Scissors\n"))

if user_choice >= 0 or user_choice < 3:
    print(f"You chose {rps[user_choice]}")
    print(f"Computer chose {rps[comp_choice]}")

if user_choice < 0 or user_choice > 3:
    print("Invalid number Entered")
elif user_choice == 0 and comp_choice == 2:
    print("You Won!")
elif user_choice == 2 and comp_choice == 0:
    print("You Lose!")
elif user_choice == comp_choice:
    print("It's a Draw")
elif user_choice>comp_choice:
    print("You Won!")
else:
    print("You Lose!")