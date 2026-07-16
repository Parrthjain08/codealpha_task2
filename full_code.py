import random

words = ["apple", "banana", "mango", "pear"]
word = random.choice(words)

guessed = ""      # Stores guessed letters
revealed = []     # Stores revealed positions

print("Welcome to Hangman!")

chance = 0

while chance < 6:
    display = ""       #shows the current state of the word
    for i in range(len(word)):
        if i in revealed:
            display += word[i]
        else:
            display += "_"

    print("Word:", display)

    # Check if the word is guessed
    if "_" not in display:
        print("You Win!,Congrats")
        break

    # Take input
    guess = input("Enter a letter: ")

    # Reveal only one occurrence of the guessed letter
    found = False
    for i in range(len(word)):
        if word[i] == guess and i not in revealed:
            revealed.append(i)
            found = True
            break

    if not found:
        chance += 1

if chance == 6:
    print("You Lose!,better luck next time")
    print("The word was:", word)
mport random

words = ["apple", "banana", "mango", "pear"]
word = random.choice(words)

guessed = ""      # Stores guessed letters
revealed = []     # Stores revealed positions

print("Welcome to Hangman!")

chance = 0

while chance < 6:
    display = ""       #shows the current state of the word
    for i in range(len(word)):
        if i in revealed:
            display += word[i]
        else:
            display += "_"

    print("Word:", display)

    # Check if the word is guessed
    if "_" not in display:
        print("You Win!,Congrats")
        break

    # Take input
    guess = input("Enter a letter: ")

    # Reveal only one occurrence of the guessed letter
    found = False
    for i in range(len(word)):
        if word[i] == guess and i not in revealed:
            revealed.append(i)
            found = True
            break

    if not found:
        chance += 1

if chance == 6:
    print("You Lose!,better luck next time")
    print("The word was:", word)
