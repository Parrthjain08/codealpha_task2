import random

words = ["apple", "banana", "mango", "pear"]
word = random.choice(words)

guessed = ""      # Stores guessed letters
revealed = []     # Stores revealed positions

print("Welcome to Hangman!")

chance = 0
