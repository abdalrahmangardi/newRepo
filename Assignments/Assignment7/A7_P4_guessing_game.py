secret = 7 
attempts = 0
guess = int(input("Guess the secret number (1-10): "))
if guess == secret:
    print("Correct! You got it on the first try!")
else:
    attempts += 1
    while guess != secret:
        if guess > secret:
            print("Too high. Try again.")
            attempts += 1
            guess = int(input("Guess the secret number (1-10): "))
        else:
            print("Too low. Try again.")
            attempts += 1
            guess = int(input("Guess the secret number (1-10): "))

    print(f"Correct! You got it in {attempts} attempts.")