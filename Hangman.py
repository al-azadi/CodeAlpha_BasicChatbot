import random

WORD_LIST = ["sifat", "labib", "jakob", "mamun", "tasin"]

HANGMAN_PICS = [
    """
     +---+
         |
         |
         |
        ===""",
    """
     +---+
     O   |
         |
         |
        ===""",
    """
     +---+
     O   |
     |   |
         |
        ===""",
    """
     +---+
     O   |
    /|   |
         |
        ===""",
    """
     +---+
     O   |
    /|\  |
         |
        ===""",
    """
     +---+
     O   |
    /|\  |
    /    |
        ===""",
    """
     +---+
     O   |
    /|\  |
    / \  |
        ==="""
]

MAX_WRONG = 6

def choose_word():
    return random.choice(WORD_LIST).lower()

def display_state(secret_word, guessed_letters, wrong_guesses):
    revealed = " ".join([c if c in guessed_letters else "_" for c in secret_word])
    print(HANGMAN_PICS[len(wrong_guesses)])
    print("Word: ", revealed)
    print("Guessed letters:", " ".join(sorted(guessed_letters)))
    print(f"Wrong guesses: {len(wrong_guesses)}/{MAX_WRONG}\n")

def play():
    secret = choose_word()
    guessed = set()
    wrongs = []

    print("Welcome to Hangman!")
    while True:
        display_state(secret, guessed, wrongs)

        if all(c in guessed for c in secret):
            print("🎉 You won! The word was:", secret)
            break
        if len(wrongs) >= MAX_WRONG:
            print("💀 You lost. The word was:", secret)
            break

        guess = input("Enter a letter (or full word to guess): ").strip().lower()
        if not guess:
            continue

        if len(guess) == 1:
            if not guess.isalpha():
                print("Please enter a letter.")
                continue
            if guess in guessed or guess in wrongs:
                print("You already tried that letter.")
                continue
            if guess in secret:
                guessed.add(guess)
                print("Good guess!\n")
            else:
                wrongs.append(guess)
                print("Wrong guess!\n")
        else:
            # player tries to guess whole word
            if guess == secret:
                print("🎉 Correct! You guessed the whole word:", secret)
                break
            else:
                print("Incorrect whole-word guess. Penalty: counts as one wrong guess.")
                wrongs.append(guess)

if __name__ == "__main__":
    play()
