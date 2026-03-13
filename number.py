import random

def choose_difficulty():
    print("\nSelect Difficulty Level:")
    print("1. Easy   (1 - 10)")
    print("2. Medium (1 - 50)")
    print("3. Hard   (1 - 100)")

    while True:
        choice = input("Choose option (1/2/3): ")

        if choice == "1":
            return 1, 10
        elif choice == "2":
            return 1, 50
        elif choice == "3":
            return 1, 100
        else:
            print("Invalid choice! Try again.")

def play_game():
    low, high = choose_difficulty()
    secret_number = random.randint(low, high)
    attempts = 0

    print(f"\nI have chosen a number between {low} and {high}. Try to guess it!")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1
        except ValueError:
            print("Please enter a valid number.")
            continue

        if guess < secret_number:
            print("Too Low! Try again.")
        elif guess > secret_number:
            print("Too High! Try again.")
        else:
            print(f"🎉 Correct! You guessed it in {attempts} attempts.")
            return attempts

def main():
    best_score = None

    while True:
        print("\n--- Number Guessing Game ---")
        attempts = play_game()

        if best_score is None or attempts < best_score:
            best_score = attempts
            print(f"🏆 New Best Score: {best_score} attempts!")

        print("\nDo you want to play again?")
        print("1. Yes")
        print("2. No")

        choice = input("Choose option: ")

        if choice != "1":
            print("Thanks for playing! Goodbye.")
            break

if __name__ == "__main__":
    main()