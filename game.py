
ROWS = 6
COLS = 7
EMPTY = 0
YELLOW = 1
RED = 2

def create_board():
    return [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]

def print_board(board):
    print("\n  1 2 3 4 5 6 7")
    for row in board:
        print(" ", " ".join(
            "." if cell == EMPTY else
            "Y" if cell == YELLOW else "R"
            for cell in row
        ))
    print()

def get_legal_moves(board):
    return [c for c in range(COLS) if board[0][c] == EMPTY]

def make_move(board, col, player):
    if player not in (YELLOW, RED) or col not in get_legal_moves(board):
        return None

    for row in range(ROWS - 1, -1, -1):
        if board[row][col] == EMPTY:
            board[row][col] = player
            return row
    return None

def undo_move(board, col):
    if not isinstance(col, int) or not 0 <= col < COLS:
        return None

    for row in range(ROWS):
        if board[row][col] != EMPTY:
            player = board[row][col]
            board[row][col] = EMPTY
            return player
    return None

def winner(board):
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]

    for r in range(ROWS):
        for c in range(COLS):
            player = board[r][c]
            if player == EMPTY:
                continue

            for dr, dc in directions:
                if all(
                    0 <= r + i * dr < ROWS
                    and 0 <= c + i * dc < COLS
                    and board[r + i * dr][c + i * dc] == player
                    for i in range(4)
                ):
                    return player
    return None

def is_terminal(board):
    return winner(board) is not None or not get_legal_moves(board)
