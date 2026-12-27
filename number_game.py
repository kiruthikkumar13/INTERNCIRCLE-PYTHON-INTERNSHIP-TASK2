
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

        print("\n--- Number Guessing Game ---")
        print("Guess a number between 1 and 100")
        print("You have 10 attempts.")

        # Guessing loop
        while attempts < max_attempts:
            try:
                guess = int(input("\nEnter your guess: "))

                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100.")
                    continue

                attempts += 1

                if guess == secret_number:
                    score = 100 - (attempts - 1) * 10

                    print("\nCongratulations! You guessed correctly.")
                    print("Correct number:", secret_number)
                    print("Attempts used:", attempts)
                    print("Your score:", score)

                    if score > best_score:
                        best_score = score

                    break

                elif guess < secret_number:
                    print("Too low! Try a higher number.")

                else:
                    print("Too high! Try a lower number.")

                print("Attempts remaining:", max_attempts - attempts)

            except ValueError:
                print("Invalid input! Please enter a whole number.")

        # Display result if all attempts are used
        if attempts == max_attempts and guess != secret_number:
            print("\nGame over! You have used all your attempts.")
            print("The correct number was:", secret_number)
            print("Your score: 0")

        print("Best score:", best_score)

        # Ask to play again
        play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()

        if play_again != "yes":
            break


# Word counter using a text file
def word_counter():
    filename = input("\nEnter the text file name: ").strip()

    try:
        # Read text file
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read().lower()

        # Remove punctuation
        text = text.translate(str.maketrans("", "", string.punctuation))

        # Split text into words
        words = text.split()

        if not words:
            print("The file is empty.")
            return

        # Count word frequency
        word_counts = Counter(words)

        # Display word statistics
        print("\n--- Word Count Results ---")
        print("Total words:", len(words))
        print("Unique words:", len(word_counts))

        # Display top 10 words
        print("\nMost Frequently Used Words")
        print("--------------------------")
        print(f"{'Word':<15}{'Count':>5}")
        print("--------------------------")

        for word, count in word_counts.most_common(10):
            print(f"{word:<15}{count:>5}")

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
        print("3. Quit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            number_guessing_game()

        elif choice == "2":
            word_counter()

        elif choice == "3":
            print("\nThank you for using the program!")
            break

        else:
            print("Invalid choice! Please select 1, 2 or 3.")


if __name__ == "__main__":
    main()
