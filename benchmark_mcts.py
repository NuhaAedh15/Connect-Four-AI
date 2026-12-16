"""Measure MCTS search time from an empty board with Yellow to move."""

import csv
from random import Random
from statistics import mean, stdev

from game import YELLOW, create_board
from mcts import mcts_move

BUDGETS = (100, 1000, 2000)
SEEDS = (0, 1, 2, 3, 4)


def main():
    print(f"{'Budget':>8} {'Mean (s)':>10} {'SD (s)':>10}   Columns (seeds 0-4)")
    with open("mcts_timings.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(("simulations", "seed", "column", "elapsed_seconds"))
        for budget in BUDGETS:
            trials = []
            for seed in SEEDS:
                column, completed, seconds = mcts_move(
                    create_board(), YELLOW, budget, rng=Random(seed)
                )
                trials.append((column + 1, seconds))
                writer.writerow((completed, seed, column + 1, f"{seconds:.9f}"))
            columns, times = zip(*trials)
            print(f"{budget:8d} {mean(times):10.6f} {stdev(times):10.6f}   {', '.join(map(str, columns))}")


if __name__ == "__main__":
    main()
