import random
import time

def get_random_word():
    words = [ #Niranjan pls make a list of these words
        "python", "processing", "looping", "programming", "computer",
        "terminal", "keyboard", "function", "variable", "condition" 
    ]
    return random.choice(words)

def display_hangman(tries):
    stages = [
        """
           -----
           |   |
           O   |
          /|\\  |
          / \\  |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
          /    |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
               |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
          /|   |
               |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
           |   |
               |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
               |
               |
               |
        =========
        """,
        """
           -----
           |   |
               |
               |
               |
               |
        =========
        """
    ]
    return stages[tries]

def play():
    word = get_random_word()
    word_letters = set(word)
    guessed_letters = set()
    tries = 6

    print("Welcome to Hangman!")
    print("The letters you have to guess are related to programming!")
    print("If yo ulose, the game will automatically close....")
    print(display_hangman(tries))
    print("_ " * len(word))

    while tries > 0 and word_letters:
        guess = input("Guess a letter: ").lower()
        if not guess.isalpha() or len(guess) != 1:
            print("Please enter a single alphabetic character.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.add(guess)
        if guess in word_letters:
            word_letters.remove(guess)
            print("Good guess!")
        else:
            tries -= 1
            print("Wrong guess.")
        print(display_hangman(tries))
        print("Word: ", end="")
        print(" ".join([letter if letter in guessed_letters else "_" for letter in word]))
        print("Guessed letters:", " ".join(sorted(guessed_letters)))

    if not word_letters:
        print(f"Congratulations! You guessed the word '{word}'.")
    else:
        print(f"Sorry, you lost. The word was '{word}'.")

if __name__ == "__main__":
    play()
'''
   Copyright 2025 Abhir Borawake, Rudra Shivhare

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
'''