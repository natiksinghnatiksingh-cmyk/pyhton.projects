import random

total_score = 0
games_played = 0
games_won = 0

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
            points_per_attempt = 10
            winning_bonus = 50
            break

        elif choice == "2":
            max_number = 100
            max_attempts = 7
            difficulty = "Medium"
            points_per_attempt = 20
            winning_bonus = 100
            break

        elif choice == "3":
            max_number = 200
            max_attempts = 5
            difficulty = "Hard"
            points_per_attempt = 30
            winning_bonus = 150
            break

        else:
            print("Invalid choice! Please select 1, 2, or 3.")

    # Start a new round
    secret_number = random.randint(1, max_number)
    attempts = 0
    round_score = 0
    games_played += 1

    print(f"\nYou selected {difficulty} mode!")
    print(f"Guess a number between 1 and {max_number}.")
    print(f"You have {max_attempts} attempts.")

    # Guessing loop
    while attempts < max_attempts:

        try:
            guess = int(input("\nEnter your guess: "))

            if guess < 1 or guess > max_number:
                print(f"Enter a number between 1 and {max_number}!")
                continue

            attempts += 1

            if guess == secret_number:

                games_won += 1

                remaining = max_attempts - attempts

                round_score = (
                    winning_bonus
                    + remaining * points_per_attempt
                )

                total_score += round_score

                print("\nCongratulations! You won!")
                print(f"You guessed correctly in {attempts} attempts!")
                print(f"Round Score: {round_score}")
                print(f"Total Score: {total_score}")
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
        print("Round Score: 0")
        print(f"Total Score: {total_score}")

    # Display statistics
    print("\n===== PLAYER STATISTICS =====")
    print(f"Games Played: {games_played}")
    print(f"Games Won: {games_won}")
    print(f"Games Lost: {games_played - games_won}")
    print(f"Total Score: {total_score}")

    # Play again
    while True:

        play_again = input(
            "\nDo you want to play again? (yes/no): "
        ).strip().lower()

        if play_again in ("yes", "no"):
            break

        print("Invalid choice! Please enter yes or no.")

    if play_again == "no":
        print("\n===== FINAL SCORE =====")
        print(f"Total Games: {games_played}")
        print(f"Games Won: {games_won}")
        print(f"Games Lost: {games_played - games_won}")
        print(f"Final Score: {total_score}")
        print("\nThanks for playing!")
        break