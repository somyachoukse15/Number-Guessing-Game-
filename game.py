"""A replayable command-line number guessing game."""
import random

LOWER_BOUND = 1
UPPER_BOUND = 20
MAX_ATTEMPTS = 5


def get_guess():
    """Ask until the player enters a valid number in the allowed range."""
    while True:
        raw_guess = input(f"Enter a number ({LOWER_BOUND}-{UPPER_BOUND}): ").strip()
        try:
            guess = int(raw_guess)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if not LOWER_BOUND <= guess <= UPPER_BOUND:
            print(f"Your guess must be between {LOWER_BOUND} and {UPPER_BOUND}.")
            continue
        return guess


def play_round():
    """Play one round and return whether the player won."""
    secret_number = random.randint(LOWER_BOUND, UPPER_BOUND)
    print(f"\nI have selected a number between {LOWER_BOUND} and {UPPER_BOUND}.")
    print(f"You have {MAX_ATTEMPTS} valid guesses. Good luck!")

    for attempt in range(1, MAX_ATTEMPTS + 1):
        print(f"\nAttempt {attempt} of {MAX_ATTEMPTS}")
        guess = get_guess()

        if guess == secret_number:
            print(f"Correct! You guessed it in {attempt} attempt(s).")
            return True
        if guess < secret_number:
            print("Too low. Try a higher number.")
        else:
            print("Too high. Try a lower number.")

    print(f"Out of attempts! The number was {secret_number}.")
    return False


def ask_to_play_again():
    """Return True when the player chooses to play another round."""
    while True:
        answer = input("\nWould you like to play again? (y/n): ").strip().casefold()
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        print("Please enter y or n.")


def main():
    print("=" * 36)
    print("       NUMBER GUESSING GAME")
    print("=" * 36)

    wins = 0
    rounds = 0

    while True:
        rounds += 1
        if play_round():
            wins += 1
        if not ask_to_play_again():
            break

    print("\nThanks for playing!")
    print(f"Rounds played: {rounds}")
    print(f"Rounds won: {wins}")


if __name__ == "__main__":
    main()
