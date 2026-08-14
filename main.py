import random

def play_game() -> None:
    secret = random.randint(1,10)
    attempts = 0

    #print(f"{secret}")  # This line is for debugging purposes; remove it in production
    while True:
        guess = int(input("Guess a number between 1 and 10:"))
        attempts += 1
        if guess == secret:
            print(f"Correct! The number was {secret}.")
            print(f"It took {attempts} attempts to guess the number.")
            break
        elif guess < secret:
            print(f"Too Low. Try again!")
        else:
            print(f"Too High. Try again!")


def main() -> None:
    print("===== Welcome to the Guessing Game! =====")
    while True:
        play_game()
        again = input("Play again? (y/n):")
        if again != "y":
            print("Thanks for playing!")
            break



if __name__ == "__main__":
    main()