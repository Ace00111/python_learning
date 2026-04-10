""" Strategy Idea
   ↓ Player input (Rock, Paper, Scissors)
Codified Rules   
   ↓ random choice for computer
Backtested & Optimized
    ↓ Determine winner based on rules   
Need
   ↓ Keep score and play multiple rounds
   ↓ play again option
   CLI game for Rock, Paper, Scissors"""

import random
def get_player_choice():
    choices = ["rock", "paper", "scissors"]
    while True:
        player_input = input("Enter your choice (rock, paper, scissors): ").lower()
        if player_input in choices:
            return player_input
        print("Invalid choice. Please try again.")

def get_computer_choice():
    return random.choice(["rock", "paper", "scissors"])
def determine_winner(player, computer):
    if player == computer:
        return "It's a tie!"
    elif (player == "rock" and computer == "scissors") or (player == "paper" and computer == "rock") or (player == "scissors" and computer == "paper"):
        return "You win!"
    else:
        return "Computer wins!"


