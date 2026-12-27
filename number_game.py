
import random
import string
from collections import Counter


# Number guessing game
def number_guessing_game():
    best_score = 0

    while True:
        secret_number = random.randint(1, 100)
        attempts = 0
        max_attempts = 10
        won = False

        print("\n--- Number Guessing Game ---")
        print("Guess a number between 1 and 100")
        print("You have 10 attempts.")

        # Allow the player to guess
        while attempts < max_attempts:
            try:
                guess = int(input("\nEnter your guess: "))

                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100.")
                    continue

                attempts += 1

                if guess == secret_number:
                    score = 100 - (attempts - 1) * 10
                    print("Congratulations! You guessed correctly.")
                    print("Attempts used:", attempts)
                    print("Your score:", score)

                    if score > best_score:
                        best_score = score

                    won = True
                    break

                elif guess < secret_number:
                    print("Too low! Try a higher number.")

                else:
                    print("Too high! Try a lower number.")

                print("Attempts remaining:", max_attempts - attempts)

            except ValueError:
                print("Invalid input! Please enter a whole number.")

        # Display result
        if not won:
            print("\nGame over!")
            print("The correct number was:", secret_number)
            print("Your score: 0")

        print("Best score:", best_score)

        play_again = input("\nDo you want to play again? (yes/no): ").lower()

        if play_again != "yes":
            break


# Count words from a text file
def word_counter():
    filename = input("\nEnter the text file name: ").strip()

    try:
        # Read the file content
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read().lower()

        # Remove punctuation and split into words
        text = text.translate(str.maketrans("", "", string.punctuation))
        words = text.split()

        if not words:
            print("The file is empty.")
            return

        # Count word frequency
        word_counts = Counter(words)

        print("\n--- Word Count Results ---")
        print("Total words:", len(words))
        print("Unique words:", len(word_counts))

        print("\nMost Frequently Used Words:")
        print("---------------------------")

        for word, count in word_counts.most_common(10):
            print(f"{word:<15} {count}")

    except FileNotFoundError:
        print("File not found! Please check the file name.")

    except PermissionError:
        print("Permission denied! Cannot read this file.")


# Main menu
def main():
    while True:
        print("\n===== NUMBER GAME & WORD COUNTER =====")
        print("1. Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            number_guessing_game()

        elif choice == "2":
            word_counter()

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
