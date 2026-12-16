# Connect Four – Artificial Intelligence Project

## Course Information
- University: Imam Mohammad Ibn Saud Islamic University
- College: College of Computer and Information Sciences
- Department: Computer Science
- Course: Artificial Intelligence (CS1360)
- Instructor: Dr. Asma Alsaleh
- Semester: First Semester 2026/2027

## Team Members
- Nuha Alrubayyi
- Dan Alhumrani
- Sarah Almubarak
- Deem Alturki

## Project Description
This project implements an intelligent Connect Four game on a 6 × 7 board using artificial intelligence search algorithms. The system supports human-versus-AI and AI-versus-AI gameplay and evaluates the performance of both algorithms through experimental testing.

## AI Algorithms
- Minimax with Alpha-Beta Pruning and Depth-Limited Search.
- Monte Carlo Tree Search (MCTS).

## Search Configurations
- Alpha-Beta search depths: 2, 6, and 10.
- MCTS simulation budgets: 100, 1000, and 2000.
- Maximum execution time per experimental game: 30 minutes (1800 seconds).

## Project Files
- `game.py`: Game representation, legal moves, board display, and winning conditions.
- `alphabeta.py`: Minimax with Alpha-Beta Pruning and heuristic evaluation.
- `mcts.py`: Monte Carlo Tree Search implementation.
- `main.py`: Interactive Connect Four gameplay using Alpha-Beta.
- `demo_mcts.py`: Gameplay demonstration involving MCTS.
- `benchmark_mcts.py`: MCTS performance benchmarking.
- `EXPERIMENTS (1).py`: Alpha-Beta vs Alpha-Beta experiments.
- `MCTS-EXPERIMENTS (1).py`: MCTS vs MCTS experiments.
- `Comparison (1).py`: Alpha-Beta vs MCTS comparison.
- `mcts_timings.csv`: MCTS benchmark results.
- `README.md`: Project documentation.
- `LICENSE.txt`: Copyright and usage permissions.

## Requirements
- Python 3.
- No external Python libraries required.

## How to Run

Open a terminal in the project directory.

### Interactive Gameplay

    python3 main.py

### MCTS Demonstration

    python3 demo_mcts.py

### MCTS Benchmark

    python3 benchmark_mcts.py

### Experiment 1: Alpha-Beta vs Alpha-Beta

    python3 "EXPERIMENTS (1).py"

### Experiment 2: MCTS vs MCTS

    python3 "MCTS-EXPERIMENTS (1).py"

### Experiment 3: Alpha-Beta vs MCTS

    python3 "Comparison (1).py"

## Experimental Evaluation
The experiments evaluate both algorithms based on:
- Game outcomes.
- Number of moves.
- Execution time per move.
- Total game execution time.
- Search depth and simulation budget.
- Starting-player behavior.

The comparison allows each algorithm to start first in one of the two games. Deadline checks are implemented to limit experimental game execution time.

Experimental scripts export their results and individual move execution times into CSV files for further analysis.

## License
See `LICENSE.txt` for copyright and usage permissions.