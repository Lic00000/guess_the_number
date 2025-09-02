# Guess the number game v1

# import sys, random

# number = random.randint(1, 20)
# guesses = 5

# print("I am thinking of a number between 1 and 20.")
# print("You have 5 guesses")
# print("Take a guess")

# while True:  
#     guess = int(input(">"))
#     guesses += 1
    
#     if guess > number:
#         print("Your guess is to high.")
#     elif guess < number:
#         print("Your guess is to low.")
#     else:
#         print(f"Good job! You got it in {guesses} guesses!")
#         sys.exit()

#-----------------------------------------------------------------#

# Guess the number game v2

import random

number = random.randint(1, 20)
lives = 5

print("I am thinking of a number between 1 and 20")

for guesses in range(lives, 0, -1):
    plural = "es" if guesses > 1 else ""
    print(f"You have {guesses} guess{plural} left.")
    
    try:
        guess = int(input("\nTake a guess > "))
    except ValueError:
        print("Numbers only!!!")
        continue
    
    if guess > number:
        print("Your guess is too high.")
    elif guess < number:
        print("Your guess is too low.")
    else:
        break

if guess == number:
    print(f"Good job! You got it in {lives - guesses + 1} guesses!")
else: 
    print(f"You lost. The number was {number}")