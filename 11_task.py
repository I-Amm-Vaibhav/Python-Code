import random

def deal_card():
    """Returns a random card from the deck"""
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card = random.choice(cards)
    return card

def cal_score(cards):
    """Calculate the score of cards"""
    if sum(cards)==21 and len(cards)==2:
        return 0
    
    if 11 in cards and sum(cards)>21:
        cards.remove(11)
        cards.append(1)
    
    return sum(cards)

def compare(u_score, c_score):
    """Give the result after comparing scores"""
    if u_score == c_score:
        return "It's a Draw"
    elif c_score == 0:
        return "You Lose, Computer has BlackJack!"
    elif u_score == 0:
        return "You win with BlackJack!"
    elif u_score > 21:
        return "You went over 21, You Lose"
    elif c_score > 21:
        return "Computer went over 21, You Win"
    elif u_score > c_score:
        return "You Win"
    else:
        return "You Lose"


user_cards = []
computer_cards = []
user_score = -1
computer_score = -1
is_game_over = False

for i in range(2):
    user_cards.append(deal_card())
    computer_cards.append(deal_card())

while not is_game_over:
    user_score = cal_score(user_cards)
    computer_score = cal_score(computer_cards)
    print(f"Your cards: {user_cards}, current score: {user_score}")
    print(f"Computer's first card: {computer_cards[0]}")

    if user_score==0 or computer_score==0 or user_score>21:
        is_game_over = True
    else:
        user_should_deal = input("Type 'y' to get another card, type 'n' to pass: ")
        if user_should_deal == "y":
            user_cards.append(deal_card())
        else:
            is_game_over = True


while computer_score != 0 and computer_score < 17:
    computer_cards.append(deal_card())
    computer_score = cal_score(computer_cards)

print(compare(user_score, computer_score))