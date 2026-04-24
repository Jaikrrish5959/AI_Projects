# 15 — AI Snake Game

Classic Snake game with AI solvers. Watch the AI play Snake using Hamilton or Greedy strategies.

## What It Does

- **Manual Mode** — Play Snake yourself using keyboard controls
- **AI Mode** — Watch the AI solve the game automatically using:
  - **Hamilton Solver** — Follows a Hamiltonian cycle to guarantee completion
  - **Greedy Solver** — Uses a greedy heuristic for faster (but riskier) play
- GUI rendered with pygame-style graphics

## Tech Stack

- **Python** — Core game logic
- **Custom game engine** — Modular snake package with game, GUI, solver, and utilities

## Project Structure

```
15-ai-snake-game/
├── src/
│   ├── ai_snake_game.py        # Launch AI-controlled game
│   ├── manual_snake_game.py    # Launch manual game
│   └── snake/                  # Game engine package
│       ├── __init__.py
│       ├── game.py             # Core game logic & configuration
│       ├── gui.py              # Graphical interface
│       ├── base/               # Base classes
│       ├── solver/             # AI solver implementations
│       └── util/               # Utility functions
└── logs/                       # Game session logs
```

## How to Run

```bash
# Play manually
python src/manual_snake_game.py

# Watch the AI play
python src/ai_snake_game.py
```

> **Tip:** Edit `ai_snake_game.py` to switch between `GreedySolver` and `HamiltonSolver`.
