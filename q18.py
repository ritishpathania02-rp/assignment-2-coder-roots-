import random as rd
rp = rd.choice([i for i in range(1,100)])

while True:
    try:
        guess = int(input("Guess a number between 1 and 100: "))
        if guess < 1 or guess > 100:
            print("Please enter a number within the range.")
            continue
    except ValueError:
        print("Invalid input. Please enter an integer.")
        continue

    if guess < rp:
        print("Too low! Try again.")
    elif guess > rp:
        print("Too high! Try again.")
    else:
        print(f"Congratulations! You've guessed the correct number: {rp}")
        break