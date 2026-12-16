"""Run the MCTS demo using the original game and Alpha-Beta modules."""

from argparse import ArgumentParser

from game import RED, YELLOW, create_board, is_terminal, make_move, print_board, winner
from main import choose_ai_move as choose_alpha_beta
from main import human_move
from mcts import DEFAULT_SIMULATIONS, mcts_move


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("human", "ai"), default="human")
    parser.add_argument("--yellow-ai", choices=("alphabeta", "mcts"), default="alphabeta")
    parser.add_argument("--red-ai", choices=("alphabeta", "mcts"), default="mcts")
    parser.add_argument("--simulations", type=int, choices=(100, 1000, 2000),
                        default=DEFAULT_SIMULATIONS)
    args = parser.parse_args()

    board = create_board()
    player = YELLOW
    print_board(board)

    while not is_terminal(board):
        color = "Yellow" if player == YELLOW else "Red"
        agent = args.yellow_ai if player == YELLOW else args.red_ai
        if args.mode == "human" and player == YELLOW:
            column = human_move(board)
        elif agent == "mcts":
            column, completed, elapsed = mcts_move(board, player, args.simulations)
            print(f"{color} MCTS chose column {column + 1} ({completed} simulations, {elapsed:.6f} s).")
        else:
            column = choose_alpha_beta(board, player)
            print(f"{color} Alpha-Beta chose column {column + 1}.")

        make_move(board, column, player)
        print_board(board)
        player = RED if player == YELLOW else YELLOW

    result = winner(board)
    outcomes = {YELLOW: "Yellow wins!", RED: "Red wins!", None: "Draw!"}
    print(outcomes[result])


if __name__ == "__main__":
    main()
