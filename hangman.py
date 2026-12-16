
import random

# List of predefined words
words = ["python", "apple", "tiger", "school", "computer"]

# Select a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Maximum incorrect attempts
attempts = 6

print("Welcome to Hangman Game!")
print("Guess the word one letter at a time.")

# Main game loop
while attempts > 0:

    # Display the word
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Remaining attempts:", attempts)

    # Check whether the word is completely guessed
    if all(letter in guessed_letters for letter in word):
        print("Congratulations! You won!")
        break

    # Get input from player
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet!")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    # Check the guess
    if guess in word:
        print("Correct guess!")
    else:
        attempts -= 1
        print("Wrong guess!")

else:
    print("\nGame Over! You lost.")
    print("The correct word was:", word)
