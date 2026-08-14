import random

def main() -> None:
    secret = random.randint(1,10)

    #print(f"{secret}")  # This line is for debugging purposes; remove it in production
    while True:
        guess = int(input("Guess a number between 1 and 10:"))
        if guess == secret:
            print(f"Correct! The number was {secret}.")
            break
        elif guess < secret:
            print(f"Too Low. Try again!")
        else:
            print(f"Too High. Try again!")

if __name__ == "__main__":
    main()