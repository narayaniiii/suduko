import tkinter as tk

N = 9
DELAY = 1  # milliseconds (set to 0 for instant solving)

board = [[0]*9 for _ in range(9)]
original_board = [[0]*9 for _ in range(9)]

cells = [[None]*9 for _ in range(9)]

# ---------- GUI ----------

def draw_grid():
    for i in range(9):
        for j in range(9):
            entry = tk.Entry(
                root,
                width=4,
                font=("Arial", 18),
                justify="center",
                borderwidth=1
            )
            entry.grid(row=i, column=j, padx=1, pady=1)
            
            # Set background color for 3x3 blocks
            if (i // 3 + j // 3) % 2 == 0:
                entry.config(bg="#f0f0f0")
            else:
                entry.config(bg="#e0e0e0")
            
            cells[i][j] = entry


def get_board_from_input():
    global board, original_board
    board = [[0]*9 for _ in range(9)]
    
    for i in range(9):
        for j in range(9):
            val = cells[i][j].get().strip()
            if val == "":
                board[i][j] = 0
            else:
                try:
                    num = int(val)
                    if 1 <= num <= 9:
                        board[i][j] = num
                    else:
                        status_label.config(text="Invalid input! Use 1-9 or leave blank", fg="red")
                        return False
                except ValueError:
                    status_label.config(text="Invalid input! Use 1-9 or leave blank", fg="red")
                    return False
    
    original_board = [row[:] for row in board]
    return True


def update_cell(row, col, value, color):
    cells[row][col].delete(0, tk.END)
    if value != 0:
        cells[row][col].insert(0, str(value))
    cells[row][col].config(fg=color)


def clear_board():
    for i in range(9):
        for j in range(9):
            cells[i][j].delete(0, tk.END)
    status_label.config(text="Board cleared", fg="blue")


# ---------- SUDOKU LOGIC ----------

def isSafe(row, col, num):
    for x in range(9):
        if board[row][x] == num or board[x][col] == num:
            return False

    sr = row - row % 3
    sc = col - col % 3
    for i in range(3):
        for j in range(3):
            if board[sr+i][sc+j] == num:
                return False

    return True


def solveSudoku():
    for row in range(9):
        for col in range(9):
            # Only solve cells that were originally empty
            if original_board[row][col] == 0 and board[row][col] == 0:
                for num in range(1, 10):
                    if isSafe(row, col, num):
                        board[row][col] = num
                        update_cell(row, col, num, "blue")

                        if solveSudoku():
                            return True

                        board[row][col] = 0
                        update_cell(row, col, 0, "red")

                return False
    return True


def start_solver():
    if not get_board_from_input():
        return
    
    solve_button.config(state="disabled")
    status_label.config(text="Solving...", fg="blue")
    root.update_idletasks()
    
    if solveSudoku():
        status_label.config(text="✓ Solved!", fg="green")
    else:
        status_label.config(text="No solution found!", fg="red")
    
    solve_button.config(state="normal")


# ---------- MAIN ----------

root = tk.Tk()
root.title("Sudoku Solver - User Input")

draw_grid()

# Status label
status_label = tk.Label(
    root,
    text="Enter Sudoku puzzle (1-9, leave blank for empty cells)",
    font=("Arial", 10),
    fg="blue"
)
status_label.grid(row=10, column=0, columnspan=9, pady=5)

# Button frame
button_frame = tk.Frame(root)
button_frame.grid(row=11, column=0, columnspan=9, pady=10)

# Solve button
solve_button = tk.Button(
    button_frame,
    text="Solve Sudoku",
    font=("Arial", 12),
    command=start_solver,
    bg="green",
    fg="white",
    padx=10
)
solve_button.pack(side=tk.LEFT, padx=5)

# Clear button
clear_button = tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 12),
    command=clear_board,
    bg="red",
    fg="white",
    padx=10
)
clear_button.pack(side=tk.LEFT, padx=5)

root.mainloop()
