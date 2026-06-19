import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

class SudokuSolverGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Automated Sudoku Solver")
        self.root.geometry("460x540")
        self.root.resizable(False, False)
        
        lbl_title = ttk.Label(root, text="Sudoku Backtracking Solver", font=("Arial", 14, "bold"))
        lbl_title.pack(pady=10)

        # 9x9 Grid Construction Frame
        self.grid_frame = ttk.Frame(root, padding=5)
        self.grid_frame.pack()
        
        self.cells = {}
        self.create_grid()

        # Control Panel Actions
        btn_frame = ttk.Frame(root, padding=10)
        btn_frame.pack()
        
        btn_solve = ttk.Button(btn_frame, text="SOLVE PUZZLE", command=self.solve_clicked)
        btn_solve.grid(row=0, column=0, padx=10)
        
        btn_clear = ttk.Button(btn_frame, text="CLEAR GRID", command=self.clear_grid)
        btn_clear.grid(row=0, column=1, padx=10)

    def create_grid(self):
        # Generates matrix with structural borders matching traditional 3x3 box outlines
        for r in range(9):
            for c in range(9):
                # Set dynamic border thicknesses to visually separate 3x3 blocks
                pad_x = (3 if c in [3, 6] else 1, 3 if c == 8 else 1)
                pad_y = (3 if r in [3, 6] else 1, 3 if r == 8 else 1)
                
                # Input character box settings
                entry = tk.Entry(self.grid_frame, width=3, font=("Arial", 16), justify="center", bd=1, bg="#f9f9f9")
                entry.grid(row=r, column=c, padx=pad_x, pady=pad_y)
                self.cells[(r, c)] = entry

    def get_board(self):
        board = []
        for r in range(9):
            row = []
            for c in range(9):
                val = self.cells[(r, c)].get().strip()
                if val == "":
                    row.append(0)
                elif val.isdigit() and 1 <= int(val) <= 9:
                    row.append(int(val))
                else:
                    raise ValueError("Grid error. All inputs must be integer values between 1 and 9.")
            board.append(row)
        return board

    def set_board(self, board):
        for r in range(9):
            for c in range(9):
                if board[r][c] != 0:
                    self.cells[(r, c)].delete(0, tk.END)
                    self.cells[(r, c)].insert(0, str(board[r][c]))

    def clear_grid(self):
        for r in range(9):
            for c in range(9):
                self.cells[(r, c)].delete(0, tk.END)

    # --- Backtracking Core Engine Logic ---
    def is_valid(self, board, row, col, num):
        # 1. Row Validation Check
        if num in board[row]: return False
        # 2. Column Validation Check
        if num in [board[i][col] for i in range(9)]: return False
        # 3. 3x3 Subgrid Block Validation Check
        box_r, box_c = (row // 3) * 3, (col // 3) * 3
        for r in range(box_r, box_r + 3):
            for c in range(box_c, box_c + 3):
                if board[r][c] == num: return False
        return True

    def is_board_valid_on_start(self, board):
        # Checks if the user's initial grid inputs violate basic Sudoku rules before attempting to solve
        for r in range(9):
            for c in range(9):
                num = board[r][c]
                if num != 0:
                    # Temporary clear to validate duplicate entries
                    board[r][c] = 0
                    if not self.is_valid(board, r, c, num):
                        return False
                    board[r][c] = num
        return True

    def solve(self, board):
        for r in range(9):
            for c in range(9):
                if board[r][c] == 0:
                    for num in range(1, 10):
                        if self.is_valid(board, r, c, num):
                            board[r][c] = num
                            if self.solve(board):
                                return True
                            board[r][c] = 0 # Step tracking fail: backtrack triggered
                    return False
        return True

    def solve_clicked(self):
        try:
            board = self.get_board()
            
            # 1. Check for duplicate number inputs
            if not self.is_board_valid_on_start(board):
                messagebox.showerror("Invalid Board", "This puzzle has duplicate numbers in the same row, column, or 3x3 box.")
                return
            
            # 2. Inform the user if the grid is empty
            if all(cell == 0 for row in board for cell in row):
                messagebox.showwarning("Empty Grid", "Please enter some numbers before solving.")
                return

            # 3. Temporarily change cursor to busy loading mode
            self.root.config(cursor="watch")
            self.root.update()

            if self.solve(board):
                self.clear_grid()
                self.set_board(board)
                messagebox.showinfo("Success", "Sudoku Puzzle Solved!")
            else:
                messagebox.showerror("Error", "This configuration has no valid Sudoku solution.")
                
        except ValueError as e:
            messagebox.showwarning("Validation Warning", str(e))
        finally:
            # Revert cursor back to standard arrow safely
            self.root.config(cursor="")

if __name__ == "__main__":
    window = tk.Tk()
    app = SudokuSolverGUI(window)
    window.mainloop()
