# Human = X
# Computer = O
# Algorithm = Minimax

board = [" "] * 9

# Winning combinations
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


# Display Board
def display_board():
    print()
    print(" " + board[0] + " | " + board[1] + " | " + board[2])
    print("---+---+---")
    print(" " + board[3] + " | " + board[4] + " | " + board[5])
    print("---+---+---")
    print(" " + board[6] + " | " + board[7] + " | " + board[8])
    print()


# Check Winner
def check_winner(state):
    for combination in winning_combinations:
        a, b, c = combination

        if state[a] == state[b] == state[c] != " ":
            return state[a]

    return None


# Check Draw
def check_draw(state):
    return " " not in state and check_winner(state) is None


# Minimax Algorithm
def minimax(state, is_maximizing):

    winner = check_winner(state)

    if winner == "O":
        return 10

    if winner == "X":
        return -10

    if check_draw(state):
        return 0

    if is_maximizing:
        best_score =-float("inf")

        for i in range(9):
            if state[i] == " ":
                state[i] = "O"

                score = minimax(state, False)

                state[i] = " "

                best_score = max(best_score, score)

        return best_score

    else:
        best_score = float("inf")

        for i in range(9):
            if state[i] == " ":
                state[i] = "X"

                score = minimax(state, True)

                state[i] = " "

                best_score = min(best_score, score)

        return best_score


# Computer Move
def computer_move():

    best_score = -float("inf")
    best_move = None

    for i in range(9):
        if board[i] == " ":

            board[i] = "O"

            score = minimax(board, False)

            board[i] = " "

            if score > best_score:
                best_score = score
                best_move = i

    if best_move is not None:
        board[best_move] = "O"
        print("Computer chooses position:", best_move)


# Human Move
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


# AI TESTING


def run_ai_tests():

    global board

    print("\n========== AI TESTING ==========")

    # Test 1: AI Winning Move
    board = [
        "O", "O", " ",
        "X", "X", " ",
        " ", " ", " "
    ]

    computer_move()

    if board[2] == "O":
        print("TEST 1: AI Winning Move - PASS")
    else:
        print("TEST 1: AI Winning Move - FAIL")

    # Test 2: AI Blocking Move
    board = [
        "X", "X", " ",
        " ", "O", " ",
        " ", " ", " "
    ]

    computer_move()

    if board[2] == "O":
        print("TEST 2: AI Blocking Move - PASS")
    else:
        print("TEST 2: AI Blocking Move - FAIL")

    print("========== TESTING COMPLETE ==========\n")
    
    
# MAIN GAME

def play_game():

    global board

    board = [" "] * 9

    print("WELCOME TO TIC-TAC-TOE AI")
    print("Human = X | Computer = O")
    print("Enter positions from 0 to 8")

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
        computer_move()

        winner = check_winner(board)

        if winner == "O":
            display_board()
            print("Computer Wins!")
            break

        if check_draw(board):
            display_board()
            print("Game Draw!")
            break


# Program Starts Here
if __name__ == "__main__":

    run_ai_tests()

    input("Press Enter to start the game...")

    play_game()
