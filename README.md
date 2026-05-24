# Connect 4

This project is a Pygame-powered implementation of the classic Connect 4 game.

## Overview

The game is implemented in `connect4.py` and uses constants defined in `constants.py`.

- `constants.py` defines screen dimensions, colors, game spacing, and player color mapping.
- `connect4.py` contains the game logic, rendering, win detection, and the main game loop.

## Key classes and their responsibility

### `Space`
- Represents a single cell on the game board.
- Attributes:
  - `x`, `y`: screen coordinates for drawing the space.
  - `color`: current draw color for the space.
  - `owned_by`: integer representing the player that occupies the space (`0` for empty, `1` for player 1, `2` for player 2).
- Methods:
  - `set_owner(player)`: sets `owned_by` to the given player, updates `color` from `PLAYERCOLORS`, and stores the last placed space globally.
  - `draw(screen)`: renders a circle on the screen at the space coordinates using Pygame.

### `Column`
- Represents one vertical column of the Connect 4 board.
- Attributes:
  - `x`: horizontal position of the column.
  - `spaces`: list of 6 `Space` objects stacked vertically.
- Methods:
  - `add_piece(player)`: finds the lowest available `Space` in the column, assigns it to the player, and returns `True` if successful or `False` if the column is full.
  - `draw(screen)`: draws every `Space` in the column.

### `Board`
- Represents the full board made of 7 columns.
- Attributes:
  - `columns`: list of 7 `Column` objects.
- Methods:
  - `draw(screen)`: draws every column and its spaces.
  - `check_win(player)`: checks whether the specified player has four owned spaces in a row horizontally, vertically, or diagonally.

## Supporting code

### `winAnimation(screen, player)`
- Plays a simple animation when a player wins.
- Uses the globally stored `lastSpace` to expand a colored circle from the location of the last placed piece.
- Sets the `running` flag to `False` after the animation completes to end the game loop.

### `main()`
- Initializes Pygame and the display window.
- Creates a `Board` instance and starts the game loop.
- Handles events:
  - `QUIT`: exits the game.
  - `MOUSEBUTTONDOWN`: detects which column was clicked and attempts to place a piece for the current player.
- After placing a piece, it calls `Board.check_win(current_player)`.
- If a win is detected, it triggers `winAnimation` and stops the game.
- Switches between player `1` and player `2` after each successful move.
- Draws the board each frame and updates the display.

## How the parts relate

- `constants.py` defines the visual and game constants used by all classes.
- `Board` builds the board out of `Column` objects.
- Each `Column` builds itself out of `Space` objects.
- Player interaction is handled in `main()` by clicking a column and calling `add_piece`.
- The board state is evaluated by `Board.check_win`, which inspects all `Space.owned_by` values.
- When a win occurs, `winAnimation` uses the last placed `Space` to highlight the victory.

## Running the game

Run `connect4.py` with Python while Pygame is installed:

```bash
python connect4.py
```

Enjoy the game!
