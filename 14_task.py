# Contents
# Espresso 50ml Water, 18g Coffee -- $1.5
#Latte 200ml Water, 24g Coffee, 150ml Milk -- $2.5
#Cappuccino 250ml Water, 24g Coffee, 100ml Milk -- $3.0
#Coffee Machine has 300ml Water, 200ml Milk, 100g Coffee
#Coin Operated -- Penny ($0.01), Nickel($0.05), Dime($0.1), Quarter($0.25)

#Requirements
# Print report
# Check if resources are sufficient
# Process coins and check if enough coins are given and give remining amount back
# Check if the transaction is successful?

def is_resources_sufficient(ingredients):
    """Checks if the resources in the coffee Machine is sufficient for the order"""
    for item in ingredients:
        if ingredients[item] >= resources[item]:
            print(f"Sorry there isn't enough {item}.")
            return False
    return True

def process_coins():
    """Returns the total calculated from coins inserted"""
    print("Please insert coins.")
    total = int(input("How many quarters?: "))*0.25
    total += int(input("How many dimes?: "))*0.1
    total += int(input("How many nickles?: "))*0.05
    total += int(input("How many pennies?: "))*0.01
    return total

def is_transaction_successful(money_received, drink_cost):
    if money_received >= drink_cost:
        change = round(money_received - drink_cost, 2)
        print(f"Here is ${change} in change.")
        global profit
        profit += drink_cost
        return True
    else:
        print("Sorry that's not enough money. Money refunded.")
        return False
    
def make_coffee(drink_name, ingredients):
    """Deduct the required ingredients from the coffee machine."""
    for item in ingredients:
        resources[item] -= ingredients[item]
    print(f"Here is your {drink_name}☕. Enjoy!")


MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients":{
            "water": 200,
            "coffee": 24,
            "milk": 150,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients":{
            "water": 250,
            "coffee": 24,
            "milk": 100,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

profit = 0
turn_on = True

while turn_on:
    choice = input("What would you like? (espresso/latte/cappuccino): ").lower()
    if choice == "off":
        turn_on = False
    elif choice == "report":
        print(f"Water: {resources['water']}ml")
        print(f"Milk: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}g")
        print(f"Money: ${profit}")
    else:
        drink = MENU[choice]
        if is_resources_sufficient(drink['ingredients']):
            payment = process_coins()
            if is_transaction_successful(payment, drink['cost']):
                make_coffee(choice, drink['ingredients'])
        else:
            print("Insufficent Resources in Coffee Machine")
