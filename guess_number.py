import random

def play_game():
    print("Welcome to 'Guess the Number'!")
    print("I'm thinking of a number between 1 and 100.")

    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10

    while attempts < max_attempts:
        try:
            guess_str = input(f"\nAttempt {attempts + 1}/{max_attempts}. Enter your guess: ")
            if not guess_str:
                print("Please enter a number.")
                continue
            
            guess = int(guess_str)
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
            continue
        except EOFError:
            print("\nExiting game (input stream ended).")
            return

        attempts += 1

        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
            print("Too high!")
        else:
            print(f"Congratulations! You guessed the number {secret_number} in {attempts} attempts.")
            return

    print(f"\nGame over! You've used all {max_attempts} attempts.")
    print(f"The secret number was {secret_number}.")

if __name__ == "__main__":
    play_game()
