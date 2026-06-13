print("welcome to the number guessing game!")
print("I'm thinking of a number between 1 and 100.")
difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
import random
guess = 0
number = random.randint(1,100)
def loop():
    for attempt in range(0, attempts):
        guess = int(input("make a guess: "))
        if guess > number:
            print("Too high.")
            print(f"you have {attempts - attempt - 1} attempts remaining to guess the number.")
            if attempts - attempt - 1 == 0:
                print(f"You've run out of guesses, you lose. The number was {number}.")
        elif guess < number:
            print("Too low.")
            print(f"you have {attempts - attempt - 1} attempts remaining to guess the number.")
            if attempts - attempt - 1 == 0:
                print(f"You've run out of guesses, you lose. The number was {number}.")
        elif guess == number:
            print(f"You got it! The answer was {number}.")
            break

if difficulty == "easy":
    attempts = 10
    print(f"You have {attempts} attempts remaining to guess the number.")
    loop()
else:
    attempts = 5
    print(f"You have {attempts} attempts remaining to guess the number.")
    loop()
