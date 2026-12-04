# Python Class 4953
# Lesson 10 Problem 1
# Author: LCMath (1060712)

# Import needed libraries
import tkinter as tk
from tkinter import messagebox
import random
colormap = ['','blue','darkgreen','red','purple','maroon','cyan','black','dim gray'] # List for the different colors depenidng on how many bombs are adjacent to the cell

class Board: # Board object

    def __init__(self, master, width, height, numBombs): # Constructor method
        # Define needed attributes
        self.numBombs = numBombs
        self.numCells = width * height
        self.width = width
        self.height = height
        self.frame = tk.Frame(master, bg="gray")
        self.frame.pack()
        self.cells = []
        self.gameOver = False

        # Create a shuffled list with the exact number of bombs and safe cells
        bombList = [True] * self.numBombs + [False] * (self.numCells - self.numBombs)
        random.shuffle(bombList)

        # Create the grid of Cell objects and place their buttons on the board
        bombIndex = 0
        for row in range(self.height):
            rowList = []
            for column in range(self.width):
                hasBomb = bombList[bombIndex]
                bombIndex += 1
                
                cell = Cell(self.frame, row, column, self, hasBomb)
                cell.button.grid(row=row, column=column)
                rowList.append(cell)
            self.cells.append(rowList)

        # Display remaining bomb count below the grid
        self.bombsLeft = tk.Label(text=str(self.numBombs), font=("Arial", 18, "bold"))
        self.bombsLeft.pack()

    def reveal_all_bombs(self): # Method that reveals all bombs when game ends
        self.gameOver = True # Switch the gameOver attribute to True
        for row in self.cells:
            for cell in row:
                cell.button.config(state=tk.DISABLED) # Disable all the buttons
                if cell.hasBomb and not cell.uncovered:
                    cell.button.config(text='*', bg='red') # Uncover all bombs that are not revealed

    def check_for_winner(self): # Method that checks for winner
        used_counter = 0
        # Loop through ever cell in the board
        for row in self.cells:
            for cell in row:
                if cell.flagged or cell.uncovered:
                    used_counter += 1
        if used_counter == self.numCells: # If all cells have either been flagged or uncovered
            self.gameOver = True # Switch the gameOver attribute to True
            messagebox.showinfo('Minesweeper','Hooray! You win!',parent=self.frame) # Message if you win


        

class Cell: # Individual cell object

    def __init__(self, master, row, column, board, hasBomb): # Constructor method
        # Define needed attributes
        self.row = row
        self.column = column
        self.hasBomb = hasBomb
        self.uncovered = False
        self.flagged = False
        self.board = board

        # Create button and bind left-click to reveal the cell
        self.button = tk.Button(master, width=3, height=1, font=("Arial", 10, "bold"), command=self.click_cell)
        
        # Bind right-click events
        self.button.bind("<Button-2>", self.right_click_handler)
        self.button.bind("<Button-3>", self.right_click_handler)

    def click_cell(self): # Method that handles a cell being clicked
        # Prevent flagged cell from being uncovered
        if self.flagged:
            return

        self.uncovered = True
        if self.hasBomb: # If you click on a bomb
            self.button.config(text='*', bg='red')
            messagebox.showerror('Minesweeper','KABOOM! You lose.',parent=self.button) # Game over message
            self.board.reveal_all_bombs() # Reveal all bombs

        else:
            adjacentBombs = self.count_adjacent_bombs()
            if adjacentBombs > 0:
                # Show adjacent bomb count with its matching color
                color = colormap[adjacentBombs]
                self.button.config(text=str(adjacentBombs), fg=color, state=tk.DISABLED, disabledforeground=color, relief=tk.SUNKEN, bg="lightgray")
            else:
                # Uncover neighboring cells when no bombs are adjacent using recursion
                self.button.config(state=tk.DISABLED, relief=tk.SUNKEN, bg="lightgray")
                for row in range(self.row - 1, self.row + 2):
                    for column in range(self.column - 1, self.column + 2):
                        if row == self.row and column == self.column: # Skip the center cell itself
                            continue
                        # Make sure the neighbor coordinates stay within the board boundaries
                        if 0 <= row < self.board.height and 0 <= column < self.board.width:
                            neighbor = self.board.cells[row][column]
                            # Recursively reveal unflagged, uncovered adjacent cells
                            if not neighbor.uncovered and not neighbor.flagged:
                                neighbor.click_cell()
        self.board.check_for_winner() # Check for a winner

    def left_click_handler(self):
        # Ignore click if the cell is already revealed or flagged
        if self.uncovered or self.flagged or self.board.gameOver:
            return
        
        self.click_cell()

    def right_click_handler(self, event=None):
        # Ignore right click if the cell is already revealed
        if self.uncovered or self.board.gameOver:
            return
            
        self.flag_cell()

    # Place a flag (asterisk) on the cell and update the remaining bomb counter
    def flag_cell(self):
        # Do not flag cell if there are no more bombs left to find
        if self.board.numBombs == 0 and not self.flagged:
            return

        if not self.flagged: # Add flag to cell and decrease the bombs left counter
            self.flagged = True
            self.button.config(text='*')
            self.board.numBombs -= 1
        else: # Remove flag on cell and increase the bombs left counter
            self.flagged = False
            self.button.config(text='')
            self.board.numBombs += 1
        self.board.bombsLeft.config(text=str(self.board.numBombs))

        self.board.check_for_winner() # Check for a winner

    # Method to count how many bombs are in the 8 surrounding cells
    def count_adjacent_bombs(self):
        count = 0

        for row in range(self.row - 1, self.row + 2):
            for column in range(self.column - 1, self.column + 2):
                # Skip the current cell
                if row == self.row and column == self.column:
                    continue
                # Make sure the neighbor coordinates stay within the board boundaries
                if 0 <= row < self.board.height and 0 <= column < self.board.width:
                    # Increase counter if the neighboring cell has a bomb
                    if self.board.cells[row][column].hasBomb:
                        count += 1
        return count

# Function to play and set up the game; takes the width, height, and number of bombs as inputs
def play_minesweeper(width, height, numBombs):
    root = tk.Tk()
    root.title("Minesweeper")
    game = Board(root, width, height, numBombs)
    root.mainloop()

play_minesweeper(12, 10, 15) # Test case
#