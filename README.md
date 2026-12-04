# Python Tkinter Minesweeper

A classic Minesweeper game built with Python and the built-in `tkinter` GUI library.

## Features

* **Customizable Board:** Easily adjust the grid dimensions (width and height) and the number of mines.
* **Recursive Clearing:** Clicking on a cell with zero adjacent mines automatically reveals all connected safe areas.
* **Flagging System:** Mark suspected mine locations and track the remaining unflagged mines with a live counter.
* **Color-Coded Clues:** Adjacent mine counts are color-coded (1 through 8) for quick visual scanning.
* **Cross-Platform Right-Click Support:** Supports both standard right-click (`Button-3`) and macOS/two-button mouse click (`Button-2`) for flagging.

## Prerequisites

* **Python 3.x**
* **Tkinter:** Usually included with standard Python installations on Windows and macOS. If you are on Linux and encounter a missing module error, install it via your package manager (e.g., `sudo apt-get install python3-tk`).

## How to Run

1. Clone this repository or download `minesweeper.py`:
   ```bash
   git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   cd YOUR_REPO_NAME
   ```
2. Run the script:
   ```bash
   python minesweeper.py
   ```

## How to Play

* **Left-Click:** Uncover a cell.
  * If it contains a mine (`*`), the game ends.
  * If it is safe, it displays the number of mines in the 8 surrounding cells.
* **Right-Click:** Place or remove a flag (`*`) on a covered cell to mark a suspected mine.
* **Winning the Game:** Uncover all safe cells and flag all mines to win.

## Customization

To change the difficulty or board size, modify the arguments passed to `play_minesweeper(width, height, numBombs)` at the bottom of `minesweeper.py`:

```python
# Default setup: 12 columns, 10 rows, 15 bombs
play_minesweeper(12, 10, 15)
```

## Author

* **LCMath**
