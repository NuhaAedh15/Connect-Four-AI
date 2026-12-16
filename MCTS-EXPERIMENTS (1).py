from game import YELLOW, RED, create_board, make_move, winner, is_terminal
from mcts import mcts_move
from random import Random
import time
import csv


def player_name(player):
    if player == YELLOW:
        return "Yellow"
    return "Red"


def play_game(simulations, first_player):
    board = create_board()
    current_player = first_player

    yellow_time = 0
    red_time = 0
    moves = 0
    move_times = []

    game_start = time.perf_counter()
    deadline = game_start + 1800

    timed_out = False
    timeout_reason = ""

    while not is_terminal(board):

        if time.perf_counter() >= deadline:
            timed_out = True
            timeout_reason = "30-minute time limit reached"
            break

        start = time.perf_counter()

        try:
            col, visits, _ = mcts_move(
                board,
                current_player,
                simulations=simulations,
                rng=Random(moves),
                deadline=deadline
            )

            elapsed = time.perf_counter() - start

            if time.perf_counter() >= deadline:
                raise TimeoutError

        except TimeoutError:
            elapsed = time.perf_counter() - start

            move_times.append([
                moves + 1,
                player_name(current_player),
                round(elapsed, 6),
                "Timeout"
            ])

            if current_player == YELLOW:
                yellow_time += elapsed
            else:
                red_time += elapsed

            timed_out = True
            timeout_reason = "30-minute time limit reached during MCTS search"
            break

        if col is None:
            break

        make_move(board, col, current_player)
        moves += 1

        move_times.append([
            moves,
            player_name(current_player),
            round(elapsed, 6),
            "Completed"
        ])

        if current_player == YELLOW:
            yellow_time += elapsed
        else:
            red_time += elapsed

        current_player = RED if current_player == YELLOW else YELLOW

    if timed_out:
        result = "Timeout"
    else:
        result = winner(board)

        if result == YELLOW:
            result = "Yellow"
        elif result == RED:
            result = "Red"
        else:
            result = "Draw"

    return (
        result,
        moves,
        yellow_time,
        red_time,
        move_times,
        timeout_reason
    )


def run_experiments():

    budgets = [100,1000,2000]
    results = []
    all_move_times = []

    for simulations in budgets:
        for first_player in [YELLOW,RED]:

            print("\nSimulations:", simulations)
            print("Starting player:", player_name(first_player))

            start = time.perf_counter()

            (
                result,
                moves,
                yellow_time,
                red_time,
                move_times,
                timeout_reason
            ) = play_game(simulations, first_player)

            total_time = time.perf_counter() - start

            print("Winner:", result)
            print("Moves:", moves)
            print("Total time:", round(total_time, 4))

            if timeout_reason:
                print("Timeout reason:", timeout_reason)

            results.append([
                simulations,
                player_name(first_player),
                result,
                moves,
                round(yellow_time, 4),
                round(red_time, 4),
                round(total_time, 4),
                timeout_reason
            ])

            for move in move_times:
                all_move_times.append([
                    simulations,
                    player_name(first_player),
                    move[0],
                    move[1],
                    move[2],
                    move[3]
                ])

    # Save final game results in a new file
    with open("mcts_results_final.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Simulations",
            "Starting Player",
            "Winner",
            "Moves",
            "Yellow Time",
            "Red Time",
            "Total Time",
            "Timeout Reason"
        ])

        writer.writerows(results)

    # Save execution time for every attempted move
    with open("mcts_move_times_final.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Simulations",
            "Starting Player",
            "Move Number",
            "Player",
            "Execution Time (s)",
            "Status"
        ])

        writer.writerows(all_move_times)

    print("\nResults saved to mcts_results_final.csv")
    print("Per-move times saved to mcts_move_times_final.csv")


if __name__ == "__main__":
    run_experiments()
