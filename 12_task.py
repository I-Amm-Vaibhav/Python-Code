import random
# enemies = 1

# def increase_enemies():
#     global enemies
#     enemies +=1

# print(f"enimies befor calling function: {enemies}")
# increase_enemies()
# print(f"enimies befor calling function: {enemies}")



print("Welcome to the number guessing game\nGuess the number between 1 and 100")
dLevel = input("Choose difficulty Level: Type 'easy' or 'hard': ").lower()
chances = 5
if(dLevel=="easy"):
    chances = 10
print(f"You have {chances} guesses to guess the number")

number = random.randint(1,100)
guess = 0

while(chances>0):
    guess = int(input("Make a guess: "))
    if (guess==number):
        print(f"You have guessed it right! The answer is {number}")
        break
    elif(guess>number):
        print(f"Too high\nYou have {chances-1} guesses remaining")
    elif(guess<number):
        print(f"Too Low\nYou have {chances-1} guesses remaining")
    chances -= 1

if (chances==0):
    print(f"You are out of guesses, the answer is {number}")