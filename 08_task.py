# def greet():
#     print("Hello")
#     print("I hope you are good")

# greet()

#Taking Function Parameter
# def greet_with_name(name):
#     print(f"Hello {name}")
#     print(f"How do you do {name}?")

# greet_with_name("Vaibhav")

#Input with more than one Parameter
# def greet(name, location):
#     print(f"Hello {name}")
#     print(f"What is it like to live in {location}")

# greet("Vaibhav", "Vizag")

#Caeser Cipher problem
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
text = input("Type your message:\n").lower()
shift = int(input("Type the shift number:\n"))


def caeser(start_text, shift_amount, cipher_direction):
    end_text = ""
    if cipher_direction == "decode":
        shift_amount *= -1
    for char in start_text:
        if char in alphabet:
            position = alphabet.index(char)
            new_position = position + shift_amount
            if new_position > 25:
                new_position = new_position - 26
            elif new_position < 0:
                new_position = new_position + 26
            end_text += alphabet[new_position]
        else:
            end_text += char
    print(f"The {cipher_direction}d text is {end_text}")

caeser(start_text=text, shift_amount=shift, cipher_direction=direction)

