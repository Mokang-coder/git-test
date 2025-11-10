# hello.py
import random

def get_random_greeting():
    greetings = ["Hello", "Hi", "Hey", "Greetings"]
    return random.choice(greetings)

if __name__ == "__main__":
    print(f"{get_random_greeting()}, GitHub!")
    print("This is my first Python code on GitHub.")