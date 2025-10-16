# Password Generator Program
import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters= int(input("How many letters would you like in your password?\n")) 
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

# #Easy version
# password = ""
# for i in range(0, nr_letters):
#     rand_letter = int(random.random() * 52)
#     password += letters[rand_letter]

# for i in range(0, nr_symbols):
#     rand_symbol = int(random.random() * 9)
#     password += symbols[rand_symbol]

# for i in range(0, nr_numbers):
#     rand_num = int(random.random() * 10)
#     password += numbers[rand_num]

# print(password)


#Hard Version
password_list = []
for i in range(0, nr_letters):
    password_list.append(random.choice(letters))

for i in range(0, nr_symbols):
    password_list.append(random.choice(symbols))

for i in range(0, nr_numbers):
    password_list.append(random.choice(numbers))

random.shuffle(password_list)
password = ""
for i in password_list:
    password += i

print(password)