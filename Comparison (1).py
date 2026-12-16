from game import YELLOW, RED, create_board, make_move, winner, is_terminal
from alphabeta import alpha_beta_move
from mcts import mcts_move
from random import Random
import time
import csv


ALPHA_DEPTH = 10
MCTS_SIMULATIONS = 2000
TIME_LIMIT = 1800  # 30 minutes


def player_name(player):
    if player == YELLOW:
        return "Yellow"
    return "Red"


def play_game(first_player):

    board = create_board()
    current_player = first_player

    alpha_player = YELLOW
    mcts_player = RED if alpha_player == YELLOW else YELLOW

    alpha_time = 0
    mcts_time = 0
    moves = 0
    move_times = []

    start_game = time.perf_counter()
    deadline = start_game + TIME_LIMIT

    timed_out = False
    timeout_reason = ""

    while not is_terminal(board):

        if time.perf_counter() >= deadline:
            timed_out = True
            timeout_reason = "30-minute time limit reached"
            break

        start = time.perf_counter()

        try:
            if current_player == alpha_player:

                col, score, nodes, elapsed = alpha_beta_move(
                    board,
                    current_player,
                    depth=ALPHA_DEPTH,
                    deadline=deadline
                )

                elapsed = time.perf_counter() - start
                alpha_time += elapsed
                algorithm = "Alpha-Beta"

            else:

                col, visits, elapsed = mcts_move(
                    board,
                    current_player,
                    simulations=MCTS_SIMULATIONS,
                    rng=Random(moves),
                    deadline=deadline
                )

                elapsed = time.perf_counter() - start
                mcts_time += elapsed
                algorithm = "MCTS"

            if time.perf_counter() >= deadline:
                raise TimeoutError

        except TimeoutError:

            elapsed = time.perf_counter() - start
            algorithm = (
                "Alpha-Beta"
                if current_player == alpha_player
                else "MCTS"
            )

            if algorithm == "Alpha-Beta":
                alpha_time += elapsed
            else:
                mcts_time += elapsed

            move_times.append([
                moves + 1,
                player_name(current_player),
                algorithm,
                round(elapsed, 6),
                "Timeout"
            ])

            timed_out = True
            timeout_reason = (
                "30-minute time limit reached during "
                + algorithm
                + " search"
            )
            break

        if col is None:
            break

        make_move(board, col, current_player)
        moves += 1

        move_times.append([
            moves,
            player_name(current_player),
            algorithm,
            round(elapsed, 6),
            "Completed"
        ])

        current_player = RED if current_player == YELLOW else YELLOW

    total_time = time.perf_counter() - start_game

    if timed_out:
        result = "Timeout"
        algorithm_winner = "Timeout"

    else:
        result = winner(board)

        if result == YELLOW:
            result = "Yellow"
        elif result == RED:
            result = "Red"
        else:
            result = "Draw"

        if result == "Draw":
            algorithm_winner = "Draw"
        elif (
            (result == "Yellow" and alpha_player == YELLOW)
            or (result == "Red" and alpha_player == RED)
        ):
            algorithm_winner = "Alpha-Beta"
        else:
            algorithm_winner = "MCTS"

    return (
        result,
        algorithm_winner,
        moves,
        alpha_time,
        mcts_time,
        total_time,
        move_times,
        timeout_reason
    )


def run_comparison():

    results = []
    all_move_times = []

    for first_player in [YELLOW, RED]:

        print("\nStarting player:", player_name(first_player))

        (
            result,
            algorithm_winner,
            moves,
            alpha_time,
            mcts_time,
            total_time,
            move_times,
            timeout_reason
        ) = play_game(first_player)

        print("Winner:", result)
        print("Winning Algorithm:", algorithm_winner)
        print("Moves:", moves)
        print("Alpha-Beta Time:", round(alpha_time, 4))
        print("MCTS Time:", round(mcts_time, 4))
        print("Total Time:", round(total_time, 4))

        if timeout_reason:
            print("Timeout reason:", timeout_reason)

        results.append([
            ALPHA_DEPTH,
            MCTS_SIMULATIONS,
            player_name(first_player),
            result,
            algorithm_winner,
            moves,
            round(alpha_time, 4),
            round(mcts_time, 4),
            round(total_time, 4),
            timeout_reason
        ])

        for move in move_times:
            all_move_times.append([
                ALPHA_DEPTH,
                MCTS_SIMULATIONS,
                player_name(first_player),
                move[0],
                move[1],
                move[2],
                move[3],
                move[4]
            ])

    # Save comparison results
    with open("comparison_results_final.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Alpha-Beta Depth",
            "MCTS Simulations",
            "Starting Player",
            "Winner",
            "Winning Algorithm",
            "Moves",
            "Alpha-Beta Time",
            "MCTS Time",
            "Total Time",
            "Timeout Reason"
        ])

        writer.writerows(results)

    # Save execution time for every attempted move
    with open("comparison_move_times_final.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Alpha-Beta Depth",
            "MCTS Simulations",
            "Starting Player",
            "Move Number",
            "Player",
            "Algorithm",
            "Execution Time (s)",
            "Status"
        ])

        writer.writerows(all_move_times)

    print("\nResults saved to comparison_results_final.csv")
    print("Per-move times saved to comparison_move_times_final.csv")


if __name__ == "__main__":
    run_comparison()
