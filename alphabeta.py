from game import (
    ROWS, COLS, EMPTY, YELLOW, RED,
    get_legal_moves, make_move, undo_move, winner
)

import math
import time


def evaluate_window(window, player):
    score = 0
    opponent = RED if player == YELLOW else YELLOW

    if window.count(player) == 4:
        score += 100
    elif window.count(player) == 3 and window.count(EMPTY) == 1:
        score += 5
    elif window.count(player) == 2 and window.count(EMPTY) == 2:
        score += 2

    if window.count(opponent) == 3 and window.count(EMPTY) == 1:
        score -= 10

    return score


def evaluate_board(board, player):
    score = 0

    # Center column preference
    center = [board[r][COLS // 2] for r in range(ROWS)]
    score += center.count(player) * 3

    # Horizontal
    for r in range(ROWS):
        for c in range(COLS - 3):
            window = board[r][c:c + 4]
            score += evaluate_window(window, player)

    # Vertical
    for c in range(COLS):
        for r in range(ROWS - 3):
            window = [board[r + i][c] for i in range(4)]
            score += evaluate_window(window, player)

    # Diagonal down-right
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            window = [board[r + i][c + i] for i in range(4)]
            score += evaluate_window(window, player)

    # Diagonal down-left
    for r in range(ROWS - 3):
        for c in range(3, COLS):
            window = [board[r + i][c - i] for i in range(4)]
            score += evaluate_window(window, player)

    return score
def ordered_moves(board):
    moves = get_legal_moves(board)
    return sorted(moves, key=lambda c: abs(c - COLS // 2))


def minimax(board, depth, alpha, beta,
            maximizing, player, stats):

    deadline = stats.get("deadline")
    if deadline is not None and time.perf_counter() >= deadline:
        raise TimeoutError("Game time limit reached")

    stats["nodes"] += 1
    opponent = RED if player == YELLOW else YELLOW
    winning_player = winner(board)
    moves = ordered_moves(board)

    # Terminal conditions
    if winning_player == player:
        return None, 1000000 + depth

    if winning_player == opponent:
        return None, -1000000 - depth

    if not moves:
        return None, 0

    # Depth cutoff
    if depth == 0:
        return None, evaluate_board(board, player)

    best_col = moves[0]

    if maximizing:
        best_score = -math.inf

        for col in moves:
            make_move(board, col, player)

            try:
                _, score = minimax(
                    board, depth - 1, alpha, beta,
                    False, player, stats
                )
            finally:
                undo_move(board, col)

            if score > best_score:
                best_score = score
                best_col = col

            alpha = max(alpha, best_score)

            if alpha >= beta:
                break

        return best_col, best_score

    else:
        best_score = math.inf

        for col in moves:
            make_move(board, col, opponent)

            try:
                _, score = minimax(
                    board, depth - 1, alpha, beta,
                    True, player, stats
                )
            finally:
                undo_move(board, col)
            if score < best_score:
                best_score = score
                best_col = col

            beta = min(beta, best_score)

            if alpha >= beta:
                break

        return best_col, best_score

def alpha_beta_move(board, player, depth=6, deadline=None):
    stats = {"nodes": 0, "deadline": deadline}
    start = time.perf_counter()

    col, score = minimax(
        board, depth, -math.inf, math.inf,
        True, player, stats
    )

    elapsed = time.perf_counter() - start

    return col, score, stats["nodes"], elapsed