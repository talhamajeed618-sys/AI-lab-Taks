# TIC_TOK AI – Tic-Tac-Toe AI Game

## Project Overview

TIC_TOK AI is an Artificial Intelligence-based Tic-Tac-Toe game developed as a university AI project.

The game allows a human player to play against a computer-controlled AI opponent. It provides three difficulty levels: Easy, Medium, and Hard.

The project demonstrates fundamental Artificial Intelligence concepts, including game-playing strategies, decision-making, and the Minimax algorithm.

## Project Objectives

- Develop an interactive Tic-Tac-Toe game.
- Implement an AI opponent that can make intelligent decisions.
- Apply the Minimax algorithm for optimal decision-making.
- Provide multiple difficulty levels.
- Develop a graphical user interface using Python Tkinter.
- Maintain scores for Human, Computer, and Draw results.

## Technologies Used

- **Programming Language:** Python
- **GUI Framework:** Tkinter
- **AI Algorithm:** Minimax
- **Python Modules:** tkinter, random
- **Version Control:** Git and GitHub
- **Development Environment:** Visual Studio Code

## Game Features

### 1. Three Difficulty Levels

**Easy Mode**
- The computer selects a random empty position.
- It is suitable for beginners.

**Medium Mode**
- The computer checks for an immediate winning move.
- If it cannot win, it tries to block the human player's winning move.
- Otherwise, it selects a random available position.

**Hard Mode**
- Uses the Minimax algorithm.
- Evaluates possible future game states.
- Selects an optimal move.
- Plays optimally and does not lose against a perfect opponent.

### 2. Graphical User Interface

- Interactive 3×3 game board.
- Human player uses X.
- Computer player uses O.
- Difficulty selection menu.
- Game status messages.
- New Game button.
- Reset Score button.
- Responsive and resizable application window.

### 3. Scoreboard

The game maintains three scores:

- Human Wins
- Computer Wins
- Draws

The scoreboard updates automatically after each completed game.

## Artificial Intelligence Algorithm

### Minimax Algorithm

Minimax is a decision-making algorithm used in two-player games.

In this project:

- AI player (O) is the maximizing player.
- Human player (X) is the minimizing player.
- AI tries to maximize its score.
- Human is assumed to make moves that minimize the AI's score.

### Evaluation Function

| Game Result | Score |
|---|---:|
| AI Wins (O) | +10 |
| Human Wins (X) | -10 |
| Draw | 0 |

The algorithm explores possible moves and selects the move with the best outcome for the computer.

## Project Structure

```text
TIC_TOK_AI/
│
├── Tic_Tac_Toe.py
│   └── Terminal-based Tic-Tac-Toe game
│
├── tictactoegui.py
│   └── GUI-based Tic-Tac-Toe AI game
│
└── README.md
    └── Project documentation
```

## Installation and Execution

### Step 1: Install Python

Download and install Python from:

https://www.python.org/downloads/

Make sure Python is added to PATH during installation.

### Step 2: Clone the Repository

```bash
git clone https://github.com/talhamajeed618-sys/AI-lab-Taks.git
```

### Step 3: Open the Project Folder

```bash
cd AI-lab-Taks
```

### Step 4: Run the GUI Application

```bash
python tictactoegui.py
```

### Step 5: Run the Terminal Version

```bash
python Tic_Tac_Toe.py
```

## How to Play

1. Launch the GUI application.
2. Select a difficulty level.
3. Click any empty cell on the 3×3 board.
4. The human player plays as X.
5. The computer responds as O.
6. Continue until a player wins or the game ends in a draw.
7. Use New Game to start another round.
8. Use Reset Score to reset all scoreboard values.

## Testing

The project was tested for the following features:

- GUI launch and window controls.
- Board interaction.
- New Game functionality.
- Reset Score functionality.
- Easy difficulty mode.
- Medium difficulty mode.
- Hard difficulty mode.
- Human winning condition.
- Computer winning condition.
- Draw condition.
- Scoreboard updates.
- Prevention of additional moves after game completion.

## Learning Outcomes

Through this project, we learned:

- Basic concepts of Artificial Intelligence.
- Game-playing AI.
- Minimax decision-making.
- Maximizing and minimizing strategies.
- Python programming.
- GUI development using Tkinter.
- Testing and debugging.
- Git and GitHub version control.

## Future Improvements

- Add an unbeatable AI using an optimized Minimax algorithm.
- Add Alpha-Beta Pruning.
- Add sound effects.
- Add game statistics and match history.
- Improve the graphical interface.

## Conclusion

TIC_TOK AI demonstrates how Artificial Intelligence can be applied to a classic two-player game. By implementing the Minimax algorithm and multiple difficulty levels, the project provides a practical understanding of intelligent decision-making and game-playing strategies.

**Project:** Artificial Intelligence – Tic-Tac-Toe AI
