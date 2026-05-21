from game.Piece import Piece

# Class to represent the game board
class Board:
    def __init__(self):
        # 4x4 grid initialized with None (0 is a valid Piece ID)
        self.grid = [[None for _ in range(4)] for _ in range(4)]

        # Dictionary of all 16 Piece objects {id: Piece}
        self.pieces = self._initialize_pieces()

        # Set of IDs currently not on the board
        self.available_pieces = set(self.pieces.keys())

    def _initialize_pieces(self):
        """Generates the 16 unique pieces based on binary combinations."""
        pieces = {}

        for color in [0,1]:
            for tall in [0,1]:
                for square in [0, 1]:
                    for hollow in [0,1]:
                        p = Piece(color, tall, square, hollow)
                        pieces[p.id] = p

        return pieces


    def place_piece(self, piece_id, x, y):
        """
            Places a piece on the board.

            Args:
                piece_id (int): The piece ID.
                x (int): The row.
                y (int): The column.

            Returns:
                 bool: True if successful, False if move is invalid.
        """

        # Check if the piece is available
        if piece_id not in self.available_pieces:
            return False

        # Check if the grid in the row and col is available
        if self.grid[x][y] is not None:
            return False

        # Place the piece and remove it from the set of the available pieces
        self.grid[x][y] = piece_id
        self.available_pieces.remove(piece_id)
        return True

    def check_winner(self):
        """Checks rows, columns, and diagonals for a winning line."""

        # Check rows
        for row in self.grid:
            if self.check_four(row): return True

        # Check columns
        for col in range(4):
            column = [self.grid[row][col] for row in range(4)]
            if self.check_four(column): return True

        # Check main diagonal (top-left to bottom-right)
        diag1 = [self.grid[i][i] for i in range(4)]
        if self.check_four(diag1): return True

        # Check second-diagonal (top-right to bottom-left)
        diag2 = [self.grid[i][3-i] for i in range(4)]
        if self.check_four(diag2): return True

        return False

    def check_four(self, pieces):
        """
            Determines if 4 pieces share at least one common attribute.
            Uses bitwise AND for shared '1's and OR for shared '0's.

            Args:
                pieces (list): A list of the id of the four pieces.

            Returns:
                bool: True if pieces are shared, False otherwise.
        """

        if None in pieces:
            return False

        a, b, c, d = pieces

        # If any bit is '1' across all four pieces, shared_one will be > 0
        shared_one = a & b & c & d

        # If any bit is '0' across all four pieces, shared_zero will be < 15 (1111)
        shared_zero = a | b | c | d

        return (shared_one != 0 ) or (shared_zero != 15)

    def is_full(self):
        """Checks if the board is completely filled (Draw)."""
        return len(self.available_pieces) == 0

    def get_empty_cells(self):
        return [(i,j) for i in range(4) for j in range(4) if self.grid[i][j] is None]