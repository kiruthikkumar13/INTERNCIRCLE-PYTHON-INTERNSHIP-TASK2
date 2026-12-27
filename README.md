
# Number Guessing Game & Word Counter

## InternCircle Python Internship - Project 02

This project contains two simple Python programs combined into one menu-driven application. It includes a number guessing game and a word counter that reads text from a file.

## Features

### 1. Number Guessing Game
- Generates a random number between 1 and 100.
- Allows a maximum of 10 attempts.
- Displays hints such as Too High and Too Low.
- Includes an attempt-based scoring system.
- Displays the best score.
- Allows the player to play again.

### 2. Word Counter
- Reads text from a .txt file.
- Counts the total number of words.
- Finds the number of unique words.
- Displays the 10 most frequently used words.
- Ignores uppercase and lowercase differences.
- Removes punctuation.
- Handles missing or empty files.

## Technologies Used

- Python 3
- Random Module
- String Module
- Collections Module
- File Handling

## Scoring System

The game starts with 100 points.

- 1st attempt: 100 points
- 2nd attempt: 90 points
- 3rd attempt: 80 points
- Each incorrect guess reduces the score by 10 points.
- If the player cannot guess within 10 attempts, the score is 0.

## Project Structure

```text
INTERNCIRCLE-PYTHON-INTERNSHIP-TASK2/
│
├── number_game.py
├── sample.txt
└── README.md
```

## How to Run

1. Clone this repository.

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

2. Open the project folder.

3. Run the Python file.

```bash
python number_game.py
```

4. Select an option from the main menu.

5. To use the word counter, enter sample.txt when asked for the file name.

## Learning Outcomes

Through this project, I learned how to use Python loops, conditional statements, random number generation, dictionaries, file handling, string manipulation, and word frequency counting.

## Internship Details

**InternCircle - Python Internship**

**Project 02: Number Guessing Game & Word Counter**

---
