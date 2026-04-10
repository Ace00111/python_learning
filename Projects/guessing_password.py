import random
import string

def generate_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

try:
    user_length = int(input("Enter desired password length: "))
    print(f"Your new secure password is: {generate_password(user_length)}")
except ValueError:
    print("Please enter a valid number. Using default length (12).")
    print(f"Your new secure password is: {generate_password()}")
