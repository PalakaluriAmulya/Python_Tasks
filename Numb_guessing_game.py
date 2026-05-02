import random
def number_guessing_game():
    number_to_guess = random.randint(1,100)
    attempts = 0
    print("Welcome to the Number Guessing Game!")
    while True:
        try:
            user_guess = int(input("Enter your guess (between 1 and 100):"))
            attempts += 1
            if user_guess == number_to_guess:
                print(f"=> Congratulations! You've guessed the number {number_to_guess} in {attempts} attempts!")
                break
            elif user_guess < number_to_guess:
                print("Too low! Try again. choose a higher number.")
            else:
                print("too high! Try again. choose a lower number.")
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 100.")
number_guessing_game()