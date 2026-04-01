#get a random number from 1-100, them guess if it's correct or not, then if its not you can say closer or not then after 5 tries i get to see the guessed number

import random

number = random.randint(1, 100)
guess = 0
attempts = 0
while guess != number and attempts < 5:
    guess = int(input("Guess a number between 1 and 100: "))
    attempts += 1
    if guess < number:
        print("Too low! Try again.")
    elif guess > number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You've guessed the number!")

if attempts == 10 and guess != number:
    print(f"Sorry, you've used all your attempts. The number was {number}.")

