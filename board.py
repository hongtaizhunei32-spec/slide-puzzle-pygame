from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Literal

Direction = Literal["up", "down", "left", "right"]


@dataclass
class Board:
    size: int = 3

    def __post_init__(self) -> None:
        if self.size < 2:
            raise ValueError("size must be >= 2")

        self.tiles: list[int] = self._create_solved_board()
        self.blank_index: int = self.tiles.index(0)

    def _create_solved_board(self) -> list[int]:
        nums = list(range(1, self.size * self.size))
        nums.append(0)
        return nums

    def is_solved(self) -> bool:
        return self.tiles == self._create_solved_board()

    def get_possible_moves(self) -> list[Direction]:
        moves: list[Direction] = []

        row = self.blank_index // self.size
        col = self.blank_index % self.size

        if row > 0:
            moves.append("up")
        if row < self.size - 1:
            moves.append("down")
        if col > 0:
            moves.append("left")
        if col < self.size - 1:
            moves.append("right")

        return moves

    def move(self, direction: Direction) -> bool:
        if direction not in self.get_possible_moves():
            return False

        delta = {
            "up": -self.size,
            "down": self.size,
            "left": -1,
            "right": 1,
        }[direction]

        target = self.blank_index + delta

        # swap blank and target
        self.tiles[self.blank_index], self.tiles[target] = self.tiles[target], self.tiles[self.blank_index]
        self.blank_index = target
        return True

    def shuffle(self, steps: int = 200, seed: int | None = None) -> None:
        """
        Always produces a solvable board by applying valid moves from the solved state.
        """
        if steps < 0:
            raise ValueError("steps must be >= 0")
        rng = random.Random(seed)

        last_move: Direction | None = None
        opposite: dict[Direction, Direction] = {
            "up": "down",
            "down": "up",
            "left": "right",
            "right": "left",
        }

        # Start from solved state each time for reproducibility (optional)
        self.tiles = self._create_solved_board()
        self.blank_index = self.tiles.index(0)

        for _ in range(steps):
            moves = self.get_possible_moves()
            # avoid undoing previous move when possible
            if last_move is not None and opposite[last_move] in moves and len(moves) > 1:
                moves.remove(opposite[last_move])

            m = rng.choice(moves)
            self.move(m)
            last_move = m

        # Rare case: shuffle ends up solved; push one more move
        if self.is_solved() and steps > 0:
            self.move(rng.choice(self.get_possible_moves()))

    def __repr__(self) -> str:
        # Pretty debug view (1D -> grid)
        rows = [
            self.tiles[r * self.size : (r + 1) * self.size]
            for r in range(self.size)
        ]
        return f"Board(size={self.size}, tiles={rows}, blank_index={self.blank_index})"