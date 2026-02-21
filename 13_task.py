# To do's
# Generate a random account from data
# Format the account data into printable format
# Ask user for a guess
# Check if user is correct
# Get follower count of each account and compare if user is correct
# Give user feedback on their guess
# If correct then move the B to A and generate new account for B
# Increase the score


import random

from art import logo, vs
from data import data

print(logo)
A = random.choice(data)
B = random.choice(data)
if A==B:
    B = random.choice(data)

right = True
score = 0

while(right):
    print(f"Compare A: {A['name']}, {A['description']}, from {A['country']}")
    print(vs)
    print(f"Compare B: {B['name']}, {B['description']}, from {B['country']}")
    guess = input("Who has more followers? Type 'A' or 'B': ").lower()
    if((guess=='a' and A['follower_count']>B['follower_count']) or (guess=='b' and A['follower_count']<B['follower_count'])):
        score += 1
        print(f"You guessed it right! Current score is {score}")
        A = B
        B= random.choice(data)
    else:
        print("It's a wrong guess!")
        print(f"Your final score is {score}.")
        right = False

