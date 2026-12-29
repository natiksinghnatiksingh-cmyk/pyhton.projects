import random

# Main game loop
while True:

    print("\n===== NUMBER GUESSING GAME =====")

    print("\nChoose Difficulty Level:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    # Difficulty selection
    while True:

        choice = input("\nEnter your choice (1/2/3): ")

        if choice == "1":
            max_number = 50
            max_attempts = 10
            difficulty = "Easy"
            break

        elif choice == "2":
            max_number = 100
            max_attempts = 7
            difficulty = "Medium"
            break

        elif choice == "3":
            max_number = 200
            max_attempts = 5
            difficulty = "Hard"
            break

        else:
            print("Invalid choice! Please select 1, 2, or 3.")

    # Generate a new random number
    secret_number = random.randint(1, max_number)

    # Reset attempts for every new game
    attempts = 0

    print(f"\nYou selected {difficulty} mode!")
    print(f"Guess a number between 1 and {max_number}.")
    print(f"You have {max_attempts} attempts.")

    # Guessing loop
    while attempts < max_attempts:

        try:
            guess = int(input("\nEnter your guess: "))

            # Check valid range
            if guess < 1 or guess > max_number:
                print(f"Enter a number between 1 and {max_number}!")
                continue

            attempts += 1

            if guess == secret_number:
                print("\nCongratulations! You won!")
                print(f"You guessed correctly in {attempts} attempts!")
                break

            elif guess < secret_number:
                print("Too low! Try again.")

            else:
                print("Too high! Try again.")

            remaining = max_attempts - attempts
            print(f"Attempts remaining: {remaining}")

        except ValueError:
            print("Invalid input! Please enter a valid number.")

    else:
        print("\nGame Over!")
        print(f"The correct number was {secret_number}.")

    # Play again feature
    while True:

        play_again = input(
            "\nDo you want to play again? (yes/no): "
        ).strip().lower()

        if play_again == "yes":
            print("\nStarting a new game!")
            break

        elif play_again == "no":
            print("\nThanks for playing! Goodbye!")
            break

        else:
            print("Invalid choice! Please enter yes or no.")

    # Exit the main game loop
    if play_again == "no":
        break