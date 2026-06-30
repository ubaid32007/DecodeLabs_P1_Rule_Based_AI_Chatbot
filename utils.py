"""
utils.py
Utility / helper functions for the DecodeLabs Rule-Based AI Chatbot.
Keeps chatbot.py clean by separating "mini-tool" logic (calculator,
games, generators, etc.) from the conversation/intent-matching logic.
"""

import time
import random
import string
import sys
from datetime import datetime


# ----------------------------------------------------------------
# TERMINAL / DISPLAY HELPERS
# ----------------------------------------------------------------

class Colors:
    """ANSI color codes for a colored terminal experience."""
    HEADER = "\033[95m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    BOLD = "\033[1m"
    END = "\033[0m"


def type_effect(text: str, delay: float = 0.015):
    """Prints text with a simple typing animation effect."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def loading_animation(message: str = "Loading", duration: float = 0.6):
    """Simple loading animation using dots."""
    sys.stdout.write(message)
    for _ in range(3):
        time.sleep(duration / 3)
        sys.stdout.write(".")
        sys.stdout.flush()
    print()


# ----------------------------------------------------------------
# DATE / TIME HELPERS
# ----------------------------------------------------------------

def get_time() -> str:
    return datetime.now().strftime("%I:%M:%S %p")


def get_date() -> str:
    return datetime.now().strftime("%d-%m-%Y")


def get_day() -> str:
    return datetime.now().strftime("%A")


def get_month() -> str:
    return datetime.now().strftime("%B")


def get_year() -> str:
    return datetime.now().strftime("%Y")


# ----------------------------------------------------------------
# CALCULATOR TOOLS
# ----------------------------------------------------------------

def calculator() -> str:
    """Interactive calculator with add/subtract/multiply/divide."""
    print("\nChoose Operation")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Choice : ").strip()
    try:
        num1 = float(input("First Number : "))
        num2 = float(input("Second Number : "))
    except ValueError:
        return "Invalid number entered."

    if choice == "1":
        return f"Answer = {num1 + num2}"
    elif choice == "2":
        return f"Answer = {num1 - num2}"
    elif choice == "3":
        return f"Answer = {num1 * num2}"
    elif choice == "4":
        if num2 == 0:
            return "Error: Division by zero is not allowed."
        return f"Answer = {num1 / num2}"
    else:
        return "Invalid choice."


def square(n: float) -> str:
    return f"{n} squared = {n ** 2}"


def cube(n: float) -> str:
    return f"{n} cubed = {n ** 3}"


def is_prime(n: int) -> str:
    if n < 2:
        return f"{n} is NOT a prime number."
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return f"{n} is NOT a prime number."
    return f"{n} is a prime number."


def factorial(n: int) -> str:
    if n < 0:
        return "Factorial is not defined for negative numbers."
    result = 1
    for i in range(1, n + 1):
        result *= i
    return f"{n}! = {result}"


def multiplication_table(n: int) -> str:
    lines = [f"Multiplication Table of {n}:"]
    for i in range(1, 11):
        lines.append(f"{n} x {i} = {n * i}")
    return "\n".join(lines)


def calculate_age(birth_year: int) -> str:
    current_year = datetime.now().year
    age = current_year - birth_year
    if age < 0:
        return "That birth year is in the future!"
    return f"You are approximately {age} years old."


# ----------------------------------------------------------------
# GAMES
# ----------------------------------------------------------------

def number_guessing_game():
    """Classic number guessing game (1-100)."""
    target = random.randint(1, 100)
    print("\nGuess a number between 1 and 100")
    attempts = 0
    while True:
        try:
            guess = int(input("Your Guess : "))
        except ValueError:
            print("Please enter a valid number.")
            continue
        except (EOFError, KeyboardInterrupt):
            print("\nGame interrupted.")
            return
        attempts += 1
        if guess > target:
            print("Too High")
        elif guess < target:
            print("Too Low")
        else:
            print(f"Congratulations! You guessed it in {attempts} attempts.")
            break


def rock_paper_scissors(user_choice: str) -> str:
    options = ["rock", "paper", "scissors"]
    user_choice = user_choice.lower().strip()
    if user_choice not in options:
        return "Please choose rock, paper, or scissors."

    bot_choice = random.choice(options)
    if user_choice == bot_choice:
        result = "It's a tie!"
    elif (
        (user_choice == "rock" and bot_choice == "scissors")
        or (user_choice == "paper" and bot_choice == "rock")
        or (user_choice == "scissors" and bot_choice == "paper")
    ):
        result = "You win!"
    else:
        result = "I win!"
    return f"You chose {user_choice}, I chose {bot_choice}. {result}"


def roll_dice() -> str:
    return f"You rolled a {random.randint(1, 6)} 🎲"


def coin_toss() -> str:
    return f"The coin landed on {random.choice(['Heads', 'Tails'])} 🪙"


# ----------------------------------------------------------------
# PASSWORD GENERATOR
# ----------------------------------------------------------------

def generate_password(length: int = 12) -> str:
    if length < 4:
        length = 4
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(random.choice(chars) for _ in range(length))


# ----------------------------------------------------------------
# CHAT HISTORY
# ----------------------------------------------------------------

def save_chat(history: list, filename: str = "chat_history.txt") -> str:
    try:
        with open(filename, "w", encoding="utf-8") as f:
            for i, line in enumerate(history, start=1):
                f.write(f"{i}. {line}\n")
        return f"Conversation saved to {filename}"
    except OSError as e:
        return f"Could not save chat: {e}"


def show_history(history: list) -> str:
    if not history:
        return "No chat history yet."
    lines = [f"{i}. {item}" for i, item in enumerate(history, start=1)]
    return "\n".join(lines)
