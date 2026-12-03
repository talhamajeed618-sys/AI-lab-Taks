import tkinter as tk
from tkinter import messagebox
import random

# ===================== GAME SETTINGS =====================
board = [" "] * 9
winning_combinations = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],
    [0, 3, 6], [1, 4, 7], [2, 5, 8],
    [0, 4, 8], [2, 4, 6]
]

human_score = 0
computer_score = 0
draw_score = 0
game_over = False
computer_thinking = False
pending_ai_job = None
game_id = 0

# ===================== MAIN WINDOW =====================
root = tk.Tk()
root.title("Tic-Tac-Toe AI - CEP Project")
root.geometry("600x700")
root.minsize(480, 580)
root.resizable(True, True)
root.configure(bg="#172033")

# Main container lets the window resize without hiding controls.
main = tk.Frame(root, bg="#172033")
main.pack(fill="both", expand=True, padx=12, pady=8)

title = tk.Label(main, text="TIC-TAC-TOE AI",
                 font=("Arial", 23, "bold"),
                 bg="#172033", fg="white")
title.pack(pady=(4, 1))

subtitle = tk.Label(main, text="Human (X)  VS  Computer (O)",
                    font=("Arial", 11), bg="#172033", fg="#CBD5E1")
subtitle.pack(pady=2)

# Difficulty selector
difficulty_frame = tk.Frame(main, bg="#172033")
difficulty_frame.pack(pady=5)

tk.Label(difficulty_frame, text="Difficulty:",
         font=("Arial", 11, "bold"),
         bg="#172033", fg="white").pack(side="left", padx=6)

difficulty_var = tk.StringVar(value="Hard")
difficulty_menu = tk.OptionMenu(
    difficulty_frame, difficulty_var, "Easy", "Medium", "Hard"
)
difficulty_menu.config(font=("Arial", 10), width=9,
                       bg="#334155", fg="white",
                       activebackground="#475569", highlightthickness=0)
difficulty_menu["menu"].config(bg="#334155", fg="white")
difficulty_menu.pack(side="left")

status_label = tk.Label(main, text="Your Turn (X)",
                        font=("Arial", 15, "bold"),
                        bg="#172033", fg="#38BDF8")
status_label.pack(pady=5)

# Scoreboard
score_frame = tk.Frame(main, bg="#263449", padx=8, pady=7)
score_frame.pack(fill="x", pady=5)

tk.Label(score_frame, text="SCOREBOARD",
         font=("Arial", 13, "bold"),
         bg="#263449", fg="white").pack(pady=(0, 5))

score_values = tk.Frame(score_frame, bg="#263449")
score_values.pack(fill="x")

human_label = tk.Label(score_values, text="HUMAN (X)\n0",
                       font=("Arial", 11, "bold"),
                       bg="#263449", fg="#38BDF8")
human_label.pack(side="left", expand=True)

computer_label = tk.Label(score_values, text="AI (O)\n0",
                          font=("Arial", 11, "bold"),
                          bg="#263449", fg="#FB923C")
computer_label.pack(side="left", expand=True)

draw_label = tk.Label(score_values, text="DRAWS\n0",
                      font=("Arial", 11, "bold"),
                      bg="#263449", fg="#FACC15")
draw_label.pack(side="left", expand=True)

# Controls are deliberately placed ABOVE the board so they remain visible
# on shorter laptop screens.
control_frame = tk.Frame(main, bg="#172033")
control_frame.pack(pady=7)

# Forward declarations: buttons are created before functions are called.
buttons = []

# ===================== GAME LOGIC =====================
def check_winner(state):
    for a, b, c in winning_combinations:
        if state[a] == state[b] == state[c] != " ":
            return state[a]
    return None


def check_draw(state):
    return " " not in state and check_winner(state) is None


def minimax(state, is_maximizing):
    winner = check_winner(state)
    if winner == "O":
        return 10
    if winner == "X":
        return -10
    if check_draw(state):
        return 0

    if is_maximizing:
        best_score = -float("inf")
        for i in range(9):
            if state[i] == " ":
                state[i] = "O"
                score = minimax(state, False)
                state[i] = " "
                best_score = max(best_score, score)
        return best_score

    best_score = float("inf")
    for i in range(9):
        if state[i] == " ":
            state[i] = "X"
            score = minimax(state, True)
            state[i] = " "
            best_score = min(best_score, score)
    return best_score


def find_tactical_move(player):
    for i in range(9):
        if board[i] == " ":
            board[i] = player
            wins = check_winner(board) == player
            board[i] = " "
            if wins:
                return i
    return None


def update_board():
    for i, button in enumerate(buttons):
        mark = board[i]
        color = "#38BDF8" if mark == "X" else "#FB923C" if mark == "O" else "white"
        button.config(text=mark, fg=color,
                      state="disabled" if mark != " " or game_over else "normal")


def update_scoreboard():
    human_label.config(text=f"HUMAN (X)\n{human_score}")
    computer_label.config(text=f"AI (O)\n{computer_score}")
    draw_label.config(text=f"DRAWS\n{draw_score}")


def computer_move():
    empty_positions = [i for i in range(9) if board[i] == " "]
    if not empty_positions:
        return

    mode = difficulty_var.get().lower()

    if mode == "easy":
        move = random.choice(empty_positions)
    elif mode == "medium":
        move = find_tactical_move("O")
        if move is None:
            move = find_tactical_move("X")
        if move is None:
            move = random.choice(empty_positions)
    else:
        best_score = -float("inf")
        move = None
        for i in empty_positions:
            board[i] = "O"
            score = minimax(board, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i

    if move is not None:
        board[move] = "O"
        update_board()


def check_game_result():
    global human_score, computer_score, draw_score, game_over

    winner = check_winner(board)
    if winner == "X":
        game_over = True
        human_score += 1
        status_label.config(text="YOU WIN!", fg="#22C55E")
        update_board()
        update_scoreboard()
        messagebox.showinfo("Game Over", "Congratulations! You Win!")
        return True

    if winner == "O":
        game_over = True
        computer_score += 1
        status_label.config(text="COMPUTER WINS!", fg="#FB923C")
        update_board()
        update_scoreboard()
        messagebox.showinfo("Game Over", "Computer Wins! Try Again.")
        return True

    if check_draw(board):
        game_over = True
        draw_score += 1
        status_label.config(text="GAME DRAW!", fg="#FACC15")
        update_board()
        update_scoreboard()
        messagebox.showinfo("Game Over", "The Game is Draw!")
        return True

    return False


def computer_turn(this_game_id):
    global computer_thinking, pending_ai_job

    pending_ai_job = None
    if this_game_id != game_id or game_over:
        computer_thinking = False
        return

    computer_move()
    computer_thinking = False

    if not check_game_result():
        status_label.config(text="Your Turn (X)", fg="#38BDF8")


def human_move(position):
    global computer_thinking, pending_ai_job

    if game_over or computer_thinking or board[position] != " ":
        return

    board[position] = "X"
    update_board()

    if check_game_result():
        return

    computer_thinking = True
    status_label.config(text="Computer Thinking...", fg="#FB923C")
    current_game = game_id
    pending_ai_job = root.after(350, lambda: computer_turn(current_game))


def new_game():
    global board, game_over, computer_thinking, pending_ai_job, game_id

    # Cancel any scheduled AI move from the previous round.
    game_id += 1
    if pending_ai_job is not None:
        try:
            root.after_cancel(pending_ai_job)
        except tk.TclError:
            pass
        pending_ai_job = None

    board = [" "] * 9
    game_over = False
    computer_thinking = False
    update_board()
    status_label.config(text="Your Turn (X)", fg="#38BDF8")


def reset_score():
    global human_score, computer_score, draw_score

    if messagebox.askyesno("Reset Score",
                           "Are you sure you want to reset all scores?"):
        human_score = computer_score = draw_score = 0
        update_scoreboard()
        messagebox.showinfo("Score Reset", "All scores have been reset to zero.")


# Create controls now that their callbacks exist.
new_game_button = tk.Button(
    control_frame, text="NEW GAME", font=("Arial", 10, "bold"),
    bg="#2563EB", fg="white", activebackground="#1D4ED8",
    width=13, command=new_game
)
new_game_button.pack(side="left", padx=5)

reset_button = tk.Button(
    control_frame, text="RESET SCORE", font=("Arial", 10, "bold"),
    bg="#DC2626", fg="white", activebackground="#B91C1C",
    width=13, command=reset_score
)
reset_button.pack(side="left", padx=5)

# Game board
board_frame = tk.Frame(main, bg="#172033")
board_frame.pack(pady=5, expand=True)

for i in range(9):
    button = tk.Button(
        board_frame, text=" ", font=("Arial", 25, "bold"),
        width=3, height=1, bg="#334155", fg="white",
        activebackground="#475569", relief="flat",
        command=lambda position=i: human_move(position)
    )
    button.grid(row=i // 3, column=i % 3, padx=4, pady=4, sticky="nsew")
    buttons.append(button)

for i in range(3):
    board_frame.grid_columnconfigure(i, weight=1)
    board_frame.grid_rowconfigure(i, weight=1)

footer = tk.Label(main, text="AI Project | Minimax Algorithm",
                  font=("Arial", 9), bg="#172033", fg="#94A3B8")
footer.pack(pady=(3, 0))

update_scoreboard()
update_board()
root.mainloop()
