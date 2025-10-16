import random

word_list = ["tigere", "zebraa", "camela"]

word = random.choice(word_list)
print(word)
size = len(word)
chances = 5

display = ["_"] * size
print("".join(display))

while "".join(display) != word and chances > 0:
    letter = input("Guess a letter: ").lower()
    found = False
    for i in range(size):
        if word[i] == letter:
            display[i] = letter
            found = True
    if found:
        print("Correct guess")
    elif chances==1:
        chances -= 1
        print(f"You have no more chances, You lose. The correct word is {word}")
    else:
        chances -= 1
        print(f"Wrong guess, you have more {chances} chances")

    print("".join(display))