
# ==========================================
# TIC-TAC-TOE AI PROJECT
# Human = X
# Computer = O
# Algorithms: Random, Rule-Based, Minimax
# ==========================================

import random

# Game Board
board = [" "] * 9

# Winning Combinations
winning_combinations = [
    [0, 1, 2],
    [3, 4, 5],
    [6, 7, 8],
    [0, 3, 6],
    [1, 4, 7],
    [2, 5, 8],
    [0, 4, 8],
    [2, 4, 6]
]


# ==========================================
# DISPLAY BOARD
# ==========================================

def display_board():

    print()
    print(" " + board[0] + " | " + board[1] + " | " + board[2])
    print("---+---+---")
    print(" " + board[3] + " | " + board[4] + " | " + board[5])
    print("---+---+---")
    print(" " + board[6] + " | " + board[7] + " | " + board[8])
    print()


# ==========================================
# CHECK WINNER
# ==========================================

def check_winner(state):

    for combination in winning_combinations:

        a, b, c = combination

        if state[a] == state[b] == state[c] != " ":
            return state[a]

    return None


# ==========================================
# CHECK DRAW
# ==========================================

def check_draw(state):

    return " " not in state and check_winner(state) is None


# ==========================================
# MINIMAX ALGORITHM
# ==========================================

def minimax(state, is_maximizing):

    winner = check_winner(state)

    if winner == "O":
        return 10

    if winner == "X":
        return -10

    if check_draw(state):
        return 0

    # Computer is Maximizing Player
    if is_maximizing:

        best_score = -float("inf")

        for i in range(9):

            if state[i] == " ":

                state[i] = "O"

                score = minimax(state, False)

                state[i] = " "

                best_score = max(best_score, score)

        return best_score

    # Human is Minimizing Player
    else:

        best_score = float("inf")

        for i in range(9):

            if state[i] == " ":

                state[i] = "X"

                score = minimax(state, True)

                state[i] = " "

                best_score = min(best_score, score)

        return best_score


# ==========================================
# FIND WINNING OR BLOCKING MOVE
# ==========================================

def find_tactical_move(player):

    for i in range(9):

        if board[i] == " ":

            board[i] = player

            if check_winner(board) == player:

                board[i] = " "
                return i

            board[i] = " "

    return None


# ==========================================
# COMPUTER MOVE
# ==========================================

def computer_move(difficulty="hard"):

    empty_positions = [
        i for i in range(9) if board[i] == " "
    ]

    if not empty_positions:
        return

    # EASY MODE: Random Move
    if difficulty == "easy":

        best_move = random.choice(empty_positions)

    # MEDIUM MODE: Win First, Block Second
    elif difficulty == "medium":

        best_move = find_tactical_move("O")

        if best_move is None:

            best_move = find_tactical_move("X")

        if best_move is None:

            best_move = random.choice(empty_positions)

    # HARD MODE: Minimax Algorithm
    else:

        best_score = -float("inf")
        best_move = None

        for i in empty_positions:

            board[i] = "O"

            score = minimax(board, False)

            board[i] = " "

            if score > best_score:

                best_score = score
                best_move = i

    board[best_move] = "O"

    print("Computer chooses position:", best_move)


# ==========================================
# HUMAN MOVE
# ==========================================

def human_move():

    while True:

        position = input("Enter your position (0-8): ")

        if not position.isdigit():

            print("Invalid input! Enter a number.")
            continue

        position = int(position)

        if position < 0 or position > 8:

            print("Invalid position! Choose 0-8.")
            continue

        if board[position] != " ":

            print("Cell already occupied! Choose another.")
            continue

        board[position] = "X"
        break


# ==========================================
# AI TESTING
# ==========================================

def run_ai_tests():

    global board

    print("\n========== AI TESTING ==========")

    # TEST 1: AI Winning Move

    board = [
        "O", "O", " ",
        "X", "X", " ",
        " ", " ", " "
    ]

    computer_move("hard")

    if board[2] == "O":

        print("TEST 1: AI Winning Move - PASS")

    else:

        print("TEST 1: AI Winning Move - FAIL")

    # TEST 2: AI Blocking Move

    board = [
        "X", "X", " ",
        " ", "O", " ",
        " ", " ", " "
    ]

    computer_move("hard")

    if board[2] == "O":

        print("TEST 2: AI Blocking Move - PASS")

    else:

        print("TEST 2: AI Blocking Move - FAIL")

    print("========== TESTING COMPLETE ==========\n")

    # Reset Board
    board = [" "] * 9


# ==========================================
# MAIN GAME
# ==========================================

def play_game():

    global board

    board = [" "] * 9

    print("\n================================")
    print("       WELCOME TO TIC-TAC-TOE AI")
    print("================================")

    print("Human = X | Computer = O")
    print("Enter positions from 0 to 8")

    # Difficulty Selection

    print("\nSelect Difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    while True:

        choice = input("Enter choice (1-3): ")

        if choice == "1":

            difficulty = "easy"
            print("Easy Mode Selected!")
            break

        elif choice == "2":

            difficulty = "medium"
            print("Medium Mode Selected!")
            break

        elif choice == "3":

            difficulty = "hard"
            print("Hard Mode Selected!")
            break

        else:

            print("Invalid choice! Select 1, 2, or 3.")

    # Main Game Loop

    while True:

        display_board()

        # Human Turn

        human_move()

        winner = check_winner(board)

        if winner == "X":

            display_board()
            print("Human Wins!")
            break

        if check_draw(board):

            display_board()
            print("Game Draw!")
            break

        # Computer Turn

        computer_move(difficulty)

        winner = check_winner(board)

        if winner == "O":

            display_board()
            print("Computer Wins!")
            break

        if check_draw(board):

            display_board()
            print("Game Draw!")
            break


# ==========================================
# PROGRAM STARTS HERE
# ==========================================

if __name__ == "__main__":

    run_ai_tests()

    input("Press Enter to start the game...")

    play_game()
