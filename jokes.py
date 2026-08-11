import random


def get_joke():
    jokes = [
        "Why do programmers prefer dark mode?",
        "Because light attracts bugs! 🐛😂",

        "Why was the Python developer confused?",
        "Because he couldn't find his class! 🐍😂",

        "Why did the programmer quit his job?",
        "Because he didn't get arrays! 😄"
    ]

    return random.choice(jokes)
