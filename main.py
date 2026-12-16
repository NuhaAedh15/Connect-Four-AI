from alphabeta import alpha_beta_move
from game import (YELLOW, RED, create_board, get_legal_moves,
                  make_move, winner, is_terminal, print_board)

def choose_ai_move(board, player):
    col, score, nodes, elapsed = alpha_beta_move(
        board, player, depth=6
    )

    print(f"Alpha-Beta | Depth: 6 | Nodes: {nodes}")
    print(f"Score: {score} | Time: {elapsed:.6f} seconds")

    return col

def human_move(board):
    while True:
        value = input('Choose a column (1-7): ').strip()
        try:
            col = int(value) - 1
        except ValueError:
            print('Invalid move! Please enter a number from 1 to 7.')
            continue

        if col in get_legal_moves(board):
            return col

        print('Invalid move!')

def play_game(mode):
    board = create_board()
    current_player = YELLOW
    print_board(board)

    while not is_terminal(board):
        if mode == '1' and current_player == YELLOW:
            col = human_move(board)
        else:
            col = choose_ai_move(board, current_player)
            print(f'AI player {current_player} chooses column {col + 1}.')

        make_move(board, col, current_player)
        print_board(board)

        if is_terminal(board):
            break

        current_player = RED if current_player == YELLOW else YELLOW

    winning_player = winner(board)

    if winning_player is None:
        print('Draw!')
    elif mode == '1' and winning_player == YELLOW:
        print('You win!')
    else:
        print(f'Player {winning_player} wins!')

def main():
    print('CONNECT FOUR')
    print('1. Human vs AI (human is Yellow / first)')
    print('2. AI vs AI')

    while True:
        mode = input('Select mode (1 or 2): ').strip()
        if mode in ('1', '2'):
            break
        print('Please enter 1 or 2.')

    play_game(mode)

if __name__ == '__main__':
    main()
