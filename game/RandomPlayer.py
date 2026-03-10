import random
from game.Player import Player


class RandomPlayer(Player):
    def select_piece(self, board):
        return random.choice(list(board.available_pieces))

    def select_position(self, board, piece):
        empty_cells = board.get_empty_cells()
        return random.choice(list(empty_cells))
