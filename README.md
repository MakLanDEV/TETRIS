# TETRIS

A simple 2D game known as Tetris, written entirely in Python using the Pygame library. This is my first graphical game, so it might have some flaws, but I did everything in my power to keep them to a minimum. The optimization isn't great, and lower-end devices might experience lower FPS.

## Live preview

[Click HERE](https://maklandev.github.io/TETRIS/)

## Screenshots

![Game screenshot](images/Screenshot1.png)

## Requirements

- Python 3
- Pygame

## Controls

| Key | Action |
|---|---|
| ← | Move left |
| → | Move right |
| ↑ | Rotate left |
| ↓ | Rotate right |
| Enter | Hard drop |

## Running the Game

### Android (Termux)

1. Install [Termux](https://termux.dev/).
2. Open Termux and install Python:
   ```bash
   pkg update && pkg install python
   ```
3. Install Pygame:
   ```bash
   pip install pygame
   ```
4. Install and start [Termux:X11](https://github.com/termux/termux-x11).
5. Set the display:
   ```bash
   export DISPLAY=:1
   ```
6. Navigate to the game directory and run:
   ```bash
   python main.py
   ```

### PC (Windows / Linux)

1. Install [Python](https://www.python.org/downloads/).
2. Open a terminal in the game directory.
3. Install Pygame:
   ```bash
   pip install pygame
   ```
4. Start the game:
   ```bash
   python main.py
   ```

## AI DISCLOSURE

This project was not written by AI. What you are looking at, is pure human knowledge.

## License

This project is an independent, open-source Tetris-inspired game. It was created independently and is not affiliated with, endorsed by, or developed by The Tetris Company or the original creators of Tetris.

The source code is available under an open-source license.
