import random

number = random.randint(1, 10)

print("Guess a number between 1 and 10")

while True:
    guess = int(input("Your guess: "))

    if guess == number:
        print("🎉 You guessed it right!")
        break
    elif guess < number:
        print("Too low!")
    else:
        print("Too high!")
