# Connect Four AI — Alpha-Beta vs. MCTS

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![AI](https://img.shields.io/badge/Artificial%20Intelligence-Search-blueviolet)
![Algorithms](https://img.shields.io/badge/Algorithms-Alpha--Beta%20%7C%20MCTS-green)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

## Project Overview

An intelligent Connect Four game developed in Python to investigate and compare two artificial intelligence search algorithms:

- Minimax with Alpha-Beta Pruning
- Monte Carlo Tree Search (MCTS)

The project explores the trade-off between strategic decision-making, winning performance, and computational efficiency in a competitive game environment.

The system uses a standard 6 × 7 Connect Four board and supports Human vs. AI and AI vs. AI gameplay.

## Gameplay Demo

Alpha-Beta self-play at search depth 6, showing the final board, explored nodes, move selection, and execution time. This demonstration ended in a draw.

![Alpha-Beta gameplay at depth 6](alphabeta-gameplay.png)

## Key Features

- Intelligent AI opponents
- Depth-limited search
- Heuristic evaluation
- Monte Carlo simulations
- Human vs. AI gameplay
- AI vs. AI gameplay
- Algorithm benchmarking
- Execution time measurement
- Automated experimental evaluation
- CSV results export
- Game execution time limits

## AI Algorithms

### Minimax with Alpha-Beta Pruning

Evaluates possible future game states to identify strategic moves while pruning unnecessary branches of the search tree.

Tested search depths:

- Depth 2
- Depth 6
- Depth 10

### Monte Carlo Tree Search (MCTS)

Uses simulated gameplay to explore possible moves and estimate their potential outcomes.

Tested simulation budgets:

- 100 simulations
- 1,000 simulations
- 2,000 simulations

## Experimental Methodology

Three experimental scenarios were conducted:

| Experiment | Configuration |
|---|---|
| Alpha-Beta vs. Alpha-Beta | Depths 2, 6, and 10 |
| MCTS vs. MCTS | 100, 1,000, and 2,000 simulations |
| Alpha-Beta vs. MCTS | Depth 10 vs. 2,000 simulations |

Each configuration was evaluated using two games with alternating starting players.

The evaluation considered:

- Winning algorithm
- Number of moves
- Execution time per move
- Total computation time
- Starting-player behavior

A maximum execution time of 1,800 seconds was applied to each experimental game.

## Experimental Results

### Alpha-Beta Self-Play

| Search Depth | Mean Game Time | Outcomes |
|---|---:|---|
| 2 | 0.0518 s | Two draws |
| 6 | 4.4192 s | Two draws |
| 10 | 496.2785 s | Starting player won both games |

### MCTS Self-Play

| Simulations | Mean Game Time |
|---|---:|
| 100 | 1.7838 s |
| 1,000 | 23.4478 s |
| 2,000 | 28.2239 s |

The starting player won all six MCTS self-play games.

### Final Algorithm Comparison

Alpha-Beta (Depth 10) vs. MCTS (2,000 simulations)

| Metric | Game 1 | Game 2 |
|---|---:|---:|
| Starting Algorithm | Alpha-Beta | MCTS |
| Winner | Alpha-Beta | Alpha-Beta |
| Number of Moves | 29 | 36 |
| Alpha-Beta Time | 327.6851 s | 250.9720 s |
| MCTS Time | 13.2782 s | 13.1476 s |
| Timeout | No | No |

### Key Findings

- Alpha-Beta won both direct comparison games.
- MCTS required approximately 95.4% less computation time across these two games.
- Increasing Alpha-Beta search depth significantly increased computational cost.
- Both direct comparison games completed within the 30-minute time limit.
- The results highlight a trade-off between winning performance and computational efficiency.

These findings are specific to the tested configurations and limited number of games. Additional experiments are needed to establish broader algorithm superiority.

## Technologies

- Python 3
- Artificial Intelligence
- Game Tree Search
- Heuristic Evaluation
- Monte Carlo Simulations
- Performance Benchmarking
- CSV Data Analysis

## Project Structure

| File | Description |
|---|---|
| `main.py` | Main interactive gameplay |
| `game.py` | Game logic and board representation |
| `alphabeta.py` | Minimax with Alpha-Beta Pruning |
| `mcts.py` | Monte Carlo Tree Search |
| `demo_mcts.py` | MCTS gameplay demonstration |
| `benchmark_mcts.py` | MCTS performance benchmarking |
| `EXPERIMENTS (1).py` | Alpha-Beta self-play experiments |
| `MCTS-EXPERIMENTS (1).py` | MCTS self-play experiments |
| `Comparison (1).py` | Direct algorithm comparison |
| CSV data files | Experimental results and timing data (some original filenames end in `.csv.xls`) |
| `README.md` | Project documentation |
| `LICENSE.txt` | Copyright and usage permissions |

## Getting Started

### Requirements

- Python 3.10 or newer (required by the MCTS type annotations)
- No external Python libraries required

### Clone the Repository

```bash
git clone https://github.com/NuhaAedh15/Connect-Four-AI.git
cd Connect-Four-AI
```

### Run Interactive Gameplay

```bash
python3 main.py
```

### Run MCTS Demonstration

```bash
python3 demo_mcts.py
```

For AI vs. AI gameplay with Alpha-Beta and MCTS, run:

```bash
python3 demo_mcts.py --mode ai --yellow-ai alphabeta --red-ai mcts --simulations 1000
```

### Run MCTS Benchmark

```bash
python3 benchmark_mcts.py
```

### Run Experiments

The full experiments can take several minutes or longer, with a 30-minute limit per game. Run benchmarks and experiments in a separate copy of the repository to preserve the original recorded CSV results; these scripts write output files and may overwrite existing files with the same names.

Alpha-Beta vs. Alpha-Beta:

```bash
python3 "EXPERIMENTS (1).py"
```

MCTS vs. MCTS:

```bash
python3 "MCTS-EXPERIMENTS (1).py"
```

Alpha-Beta vs. MCTS:

```bash
python3 "Comparison (1).py"
```

## Experimental Data

The repository includes experimental results and execution time measurements for further analysis.

- [Algorithm Comparison Results](comparison_results_final.csv)
- [Comparison Move Execution Times](comparison_move_times_final.csv)
- [MCTS Benchmark Results](mcts_timings.csv)
- [Alpha-Beta Self-Play Results](alpha_beta_results_final.csv.xls)
- [Alpha-Beta Move Execution Times](alpha_beta_move_times_final.csv.xls)
- [MCTS Self-Play Results](mcts_results_final.csv.xls)
- [MCTS Move Execution Times](mcts_move_times_final.csv.xls)

The files ending in `.csv.xls` contain comma-separated text rather than native Excel workbooks; their original filenames are retained.

## Future Improvements

- Conduct additional experiments across multiple random seeds.
- Evaluate more search depths and simulation budgets.
- Improve heuristic evaluation strategies.
- Develop a graphical user interface.
- Explore adaptive search configurations.

## Team Members

- Nuha Alrubayyi
- Dan Alhumrani
- Sarah Almubarak
- Deem Alturki

## Academic Information

- **University:** Imam Mohammad Ibn Saud Islamic University
- **College:** College of Computer and Information Sciences
- **Department:** Computer Science
- **Course:** Artificial Intelligence (CS1360)
- **Instructor:** Dr. Asma Alsaleh
- **Semester:** First Semester 2026/2027

## License

See [LICENSE.txt](LICENSE.txt) for copyright and usage permissions. The project is available for educational and non-commercial research use under the stated attribution and permission terms.
