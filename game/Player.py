from game.Board import Board
from game.Piece import Piece

class Player:
    def __init__(self):
        pass

    def select_position(self, board, piece):
        """
        Choosing where to put the piece

        Args:
        board (Board): The board of the game.
        piece (Piece): The piece to choose.
        Returns:
            (int, int): The position of the piece.
        """
        pass

    def select_piece(self, board):
        """
        Choosing which piece to give to the opponent.
        Args:
        board (Board): The board of the game.
        Returns:
            int: the id of the piece to choose.
        """
        pass