#Hangman Game
#codeAlpha Python Internship     
import random

# List of words for the game
words = ["apple", "tiger", "python", "orange", "school"]

# Randomly selecting one word
secret_word = random.choice(words)

# This list will store guessed letters
guessed_letters = []

# Player gets only 3 wrong chances
wrong_guess = 0
maximum_wrong_guess = 3

print("===================================")
print("       WELCOME TO HANGMAN")
print("===================================")
print("Guess the word one letter at a time.")
print("You have only", maximum_wrong_guess, "wrong chances.")
print()

# Game starts here
while True:

    # Display the current word
    display_word = ""

    # To check if all letters are guessed
    word_completed = True

    for letter in secret_word:
        if letter in guessed_letters:
            display_word = display_word + letter + " "
        else:
            display_word = display_word + "_ "
            word_completed = False

    print("Word :", display_word)
    print("Wrong guesses left :", maximum_wrong_guess - wrong_guess)
    print()

    # If word is completed
    if word_completed:
        print("Congratulations!")
        print("You guessed the correct word.")
        print("The word was:", secret_word)
        break

    # Taking input from user
    user_letter = input("Enter a letter: ").lower()

    # Checking input length
    if len(user_letter) != 1:
        print("Please enter only one letter.")
        print()
        continue

    # Checking if alphabet
    if not user_letter.isalpha():
        print("Please enter only alphabets.")
        print()
        continue

    # If already guessed
    if user_letter in guessed_letters:
        print("You already guessed this letter.")
        print()
        continue

    # Save guessed letter
    guessed_letters.append(user_letter)

    # Check correct or wrong
    if user_letter in secret_word:
        print("Good! Correct guess.")
    else:
        print("Oops! Wrong guess.")
        wrong_guess = wrong_guess + 1

    print()

    # If chances are over
    if wrong_guess == maximum_wrong_guess:
        print("Game Over!")
        print("You used all your chances.")
        print("Correct word was:", secret_word)
        break

print()
print("Thank you for playing Hangman!")
