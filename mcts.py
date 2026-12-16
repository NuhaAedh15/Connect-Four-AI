"""Monte Carlo Tree Search for the Connect Four board in game.py."""

from dataclasses import dataclass, field
from math import log, sqrt
from random import Random
from time import perf_counter

from game import RED, YELLOW, get_legal_moves, make_move, winner

EXPLORATION = sqrt(2)
DEFAULT_SIMULATIONS = 1000


def other_player(player):
    return RED if player == YELLOW else YELLOW


@dataclass
class Node:
    """Track rewards from the perspective of the player who entered the node."""

    move: int | None
    player_just_moved: int
    untried_moves: list[int]
    winning_player: int | None = None
    children: list["Node"] = field(default_factory=list)
    visits: int = 0
    reward: float = 0.0

    def select_child(self):
        log_visits = log(self.visits)
        return max(
            self.children,
            key=lambda child: child.reward / child.visits
            + EXPLORATION * sqrt(log_visits / child.visits),
        )

    def expand(self, board, rng):
        move = rng.choice(self.untried_moves)
        self.untried_moves.remove(move)
        player = other_player(self.player_just_moved)
        make_move(board, move, player)
        winning_player = winner(board)
        moves = get_legal_moves(board) if winning_player is None else []
        child = Node(move, player, moves, winning_player)
        self.children.append(child)
        return child


def rollout(board, player, winning_player, rng):
    """Play random legal moves until the position ends in a win or a draw."""
    while winning_player is None:
        moves = get_legal_moves(board)
        if not moves:
            break
        make_move(board, rng.choice(moves), player)
        winning_player = winner(board)
        player = other_player(player)
    return winning_player


def mcts_move(board, player, simulations=DEFAULT_SIMULATIONS, *, rng=None, deadline=None):
    """Return (zero-based column, completed simulations, elapsed seconds).

    A terminal board returns (None, 0, elapsed). The input board is preserved.
    Pass random.Random(seed) to reproduce the search.
    """
    if player not in (YELLOW, RED):
        raise ValueError("player must be YELLOW or RED")
    if type(simulations) is not int or simulations < 1:
        raise ValueError("simulations must be a positive integer")

    start = perf_counter()
    moves = get_legal_moves(board)
    if not moves or winner(board) is not None:
        return None, 0, perf_counter() - start

    rng = Random() if rng is None else rng
    root = Node(None, other_player(player), moves)

    for _ in range(simulations):
        if deadline is not None and perf_counter() >= deadline:
            raise TimeoutError("Game time limit reached")        
        position = [row[:] for row in board]
        node = root
        path = [root]

        # Selection: descend through fully expanded nodes using UCB1.
        while not node.untried_moves and node.children:
            node = node.select_child()
            make_move(position, node.move, node.player_just_moved)
            path.append(node)

        # Expansion: add one child from the remaining legal moves.
        if node.untried_moves:
            node = node.expand(position, rng)
            path.append(node)

        # Simulation: continue with uniform random moves from the selected state.
        result = rollout(
            position, other_player(node.player_just_moved), node.winning_player, rng
        )

        # Backpropagation: credit each node from the perspective of its mover.
        for visited in reversed(path):
            visited.visits += 1
            if result is None:
                visited.reward += 0.5
            elif result == visited.player_just_moved:
                visited.reward += 1.0

    best = max(root.children, key=lambda child: (child.visits, child.reward / child.visits))
    return best.move, root.visits, perf_counter() - start
