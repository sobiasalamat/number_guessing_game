import random
import time

print("-----Welcome to the Number Guessing Game!-----")


rounds = int(input("How many rounds do you want to play? "))

score = 0
time_limit = 30
range_end = 50

for round_number in range(1, rounds + 1):
    print(f"\n--- Round {round_number} ---")
    print(f"Guess a number between 1 and {range_end}")
    print(f"You have {time_limit} seconds to guess!")

    number_to_guess = random.randint(1, range_end)
    start_time = time.time()
    guessed = False

    while True:
        guess = int(input("Guess the number: "))
        elapsed_time = time.time() - start_time

        if elapsed_time > time_limit:
            print(f"Time's up! The number was {number_to_guess}")
            break

        if guess < number_to_guess:
            print("Too low!")
        elif guess > number_to_guess:
            print("Too high!")
        else:
            print("Congratulations! You guessed the number.")
            score += 10
            guessed = True
            break

    print(f"Your score so far: {score}")


    range_end += 50
    time_limit = max(5, time_limit - 5)

print("\n----Game Over!----")
print(f"Your total score: {score}")