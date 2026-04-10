#The Concept: The user inputs a time in seconds, and the script counts down to zero, then triggers an alert (like a beep or a print statement).
import time
def countdown_timer(seconds):
    while seconds > 0:
        print(f"Time remaining: {seconds} seconds")
        time.sleep(1)
        seconds -= 1
    print("Time's up! Beep!")
user_input = int(input("Enter the countdown time in seconds: "))
countdown_timer(user_input)
