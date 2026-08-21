# Unbeatable Tic-Tac-Toe AI

A simple graphical **Tic-Tac-Toe game in Python** built with **Pygame**, featuring an AI opponent that uses the **Minimax algorithm** to make optimal moves.

## Features

* 🎮 Interactive graphical Tic-Tac-Toe board
* 🤖 Unbeatable AI opponent
* 🧠 Minimax algorithm for AI decision-making
* 🖱️ Mouse-based player controls
* 🔄 Press `R` to restart the game
* 📐 3×3 game board
* ⚡ NumPy-based board representation

## How It Works

The game represents the board as a 3×3 NumPy array:

* `0` — Empty square
* `1` — Human player
* `2` — AI player

The game checks rows, columns, and diagonals to determine whether a player has won.
The AI uses **Minimax**, recursively evaluating possible future moves and selecting the move with the best possible outcome. AI wins are rewarded with higher scores, while human wins receive lower scores.

## Requirements

Install Python and the following dependencies:

```bash
pip install pygame numpy
```

## Running the Game

Clone the repository and run the Python file:

```bash
git clone <your-repository-url>
cd <repository-name>
python Project4_Rewrite.py
```

## Controls

| Action          | Control               |
| --------------- | --------------------- |
| Place your move | Left mouse click      |
| Restart game    | `R`                   |
| Quit            | Close the game window |

## Gameplay

You play as the human player, while the computer controls the AI. The game starts with the human player, and after each valid move the AI calculates its best available move.

The game uses an 800×600 Pygame window and a 3×3 board.

## Project Structure

```text
.
├── Project4_Rewrite.py
└── README.md
```

## AI

The AI evaluates every available move using Minimax and chooses the move with the highest score. This allows the computer to play optimally rather than making random moves.

More infomation :- https://www.geeksforgeeks.org/artificial-intelligence/mini-max-algorithm-in-artificial-intelligence/

## Future Improvements

Possible extensions include:

* Add difficulty levels
* Add a score counter
* Add sound effects
* Add win/draw messages
* Improve the user interface
* Add player-vs-player mode
* Add alpha-beta pruning to optimize Minimax

## License

This project is available for educational and personal use. Add a specific open-source license if you intend to distribute or modify it publicly.
