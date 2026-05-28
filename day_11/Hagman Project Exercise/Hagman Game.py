import random

words = ["cat", "dog", "paper", "book"]
word = random.choice(words)

guessed = []
tries = 5

print(" Hangman Game Started!")

while tries > 0:
    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    guess = input("Guess a letter: ").lower()

    if guess in guessed:
        print("You already guessed that letter.")
        continue

    guessed.append(guess)

    if guess not in word:
        tries -= 1
        print("Wrong guess! Tries left:", tries)
    else:
        print("Good guess!")

    if all(letter in guessed for letter in word):
        print("\n🎉 You win! The word was:", word)
        break

if tries == 0:
    print("\n💀 You lost! The word was:", word)