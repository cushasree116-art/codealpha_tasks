# CodeAlpha Internship Project
# Project Name : Hangman Game
# Language : Python

import random

print("🎮 WELCOME TO HANGMAN GAME 🎯")

print("📌 Game Rules")
print("Guess the hidden word")
print("Enter one letter at a time")
print("You have only 6 wrong attempts")
print("If you guess the word you win")
print("If attempts become zero you lose")

word_list = [
    "python",
    "tiger",
    "school",
    "planet",
    "mobile"
]

secret_word = random.choice(word_list)

guessed_letters = []

wrong_attempts = 0

max_attempts = 6

game_over = False

while game_over == False:

    print("\nCurrent Game Status")

    display_word = ""

    for letter in secret_word:

        if letter in guessed_letters:

            display_word = display_word + letter + " "

        else:

            display_word = display_word + "_ "

    print("Current Word :", display_word)

    print("Wrong Attempts :", wrong_attempts)

    print("Remaining Attempts :", max_attempts - wrong_attempts)

    if "_" not in display_word:

        print("🎉 Congratulations")

        print("You guessed the correct word")

        print("The secret word is :", secret_word)

        game_over = True

        break

    user_guess = input("Enter a letter : ")

    user_guess = user_guess.lower()

    if len(user_guess) == 0:

        print("Please enter a letter")

        continue

    if len(user_guess) > 1:

        print("Enter only one letter")

        continue

    if user_guess.isalpha() == False:

        print("Enter alphabet letters only")

        continue

    if user_guess in guessed_letters:

        print("You already guessed this letter")

        continue

    guessed_letters.append(user_guess)

    if user_guess in secret_word:

        print("✅ Correct Guess")

    else:

        wrong_attempts = wrong_attempts + 1

        print("❌ Wrong Guess")

    print("Guessed Letters")

    for item in guessed_letters:

        print(item)

    if wrong_attempts == max_attempts:

        print("💀 Game Over")

        print("You used all attempts")

        print("Correct word was :", secret_word)

        game_over = True

print("🙏 Thank You For Playing Hangman")

print("🚀 Project Completed Successfully")