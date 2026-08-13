import random

def main() -> None:
    secret = random.randint(1,10)
    guess = int(input("Guess a number between 1 and 10:"))
    if guess == secret:
        print(f"Correct! The number was {secret}.")
    else:
        print(f"Nope, it was {secret}.")

if __name__ == "__main__":
    main()