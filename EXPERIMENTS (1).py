from game import (
        YELLOW, RED, create_board,
    make_move, winner, is_terminal
)
from alphabeta import alpha_beta_move
import time
import csv


TIME_LIMIT = 1800  # 30 minutes


def player_name(player):
    if player == YELLOW:
        return "Yellow"
    return "Red"


def play_game(depth, first_player):
    board = create_board()
    current_player = first_player

    yellow_time = 0
    red_time = 0
    moves = 0
    move_times = []

    game_start = time.perf_counter()
    deadline = game_start + TIME_LIMIT

    timed_out = False
    timeout_reason = ""

    while not is_terminal(board):

        if time.perf_counter() >= deadline:
            timed_out = True
            timeout_reason = "30-minute time limit reached"
            break

        start = time.perf_counter()

        try:
            col, score, nodes, elapsed = alpha_beta_move(
                board,
                current_player,
                depth=depth,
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
            timeout_reason = "30-minute time limit reached during Alpha-Beta search"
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

    depths = [2, 6, 10]
    results = []
    all_move_times = []

    for depth in depths:
        for first_player in [YELLOW,RED]:

            print("\nDepth:", depth)
            print("Starting player:", player_name(first_player))

            start = time.perf_counter()

            (
                result,
                moves,
                yellow_time,
                red_time,
                move_times,
                timeout_reason
            ) = play_game(depth, first_player)

            total_time = time.perf_counter() - start

            print("Winner:", result)
            print("Moves:", moves)
            print("Total time:", round(total_time, 4))

            if timeout_reason:
                print("Timeout reason:", timeout_reason)

            results.append([
                depth,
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
                    depth,
                    player_name(first_player),
                    move[0],
                    move[1],
                    move[2],
                    move[3]
                ])

    # Save final game results
    with open("alpha_beta_results_final.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Depth",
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
    with open("alpha_beta_move_times_final.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Depth",
            "Starting Player",
            "Move Number",
            "Player",
            "Execution Time (s)",
            "Status"
        ])

        writer.writerows(all_move_times)

    print("\nResults saved to alpha_beta_results_final.csv")
    print("Per-move times saved to alpha_beta_move_times_final.csv")


if __name__ == "__main__":
    run_experiments()
