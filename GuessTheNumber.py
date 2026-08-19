import random

# Computer generates a random number between 1 and 100
secret_number = random.randint(1, 100)

print("===== Guess the Number Game =====")
print("Guess a number between 1 and 100.")
print("You have only 5 attempts.\n")

max_attempts = 5

for attempt in range(1, max_attempts + 1):
    guess = int(input(f"Attempt {attempt}: Enter your guess: "))

    if guess > secret_number:
        print("Too High!\n")

    elif guess < secret_number:
        print("Too Low!\n")

    else:
        print(f"\n🎉 Congratulations! You guessed the number in {attempt} attempt(s).")
        break

else:
    print("\n❌ Sorry! You have used all 5 attempts.")
    print("The Secret Number was:",secret_number)