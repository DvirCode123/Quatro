import random

from game.Player import Player

PLAYER_1 = 0
PLAYER_2 = 1
PLAYER_MODIFIERS = {PLAYER_1: 1, PLAYER_2: -1}

class SmartPlayer(Player):
    def __init__(self, game_dict, player):
        super().__init__()
        self.game_dict = game_dict
        self.player = player
        self.opponent = 1 - player

    def evaluate_move(self, board, x, y, piece):
        """
        Evaluate a move on the board and return its score on the dict
        :param board: the original board
        :param x: the x coordinate of the piece
        :param y: the y coordinate of the piece
        :param piece: the piece
        :return: the score of the move
        """
        board.grid[x][y] = piece
        key = self.state_to_string(board.grid)
        score = self.game_dict.get(key, [0.0, 0])[0]
        board.grid[x][y] = None
        return score

    def select_piece(self, board):
        """
        Select a piece which optimaze the move (make the second player get the min value with this piece)
        :param board: the original board
        :return: the piece
        """
        available = list(board.available_pieces)
        empty_cells = board.get_empty_cells()

        # Add "brain"
        safe_pieces = []
        for piece in available:
            can_opponent_win = False
            for (x, y) in empty_cells:
                board.grid[x][y] = piece
                if board.check_winner():
                    can_opponent_win = True
                board.grid[x][y] = None
                if can_opponent_win: break

            if not can_opponent_win:
                safe_pieces.append(piece)

        choices = safe_pieces if safe_pieces else available

        # Start with random piece
        best_piece = random.choice(choices)
        best_score_for_me = float('inf')

        # Go through all the pieces and choose the best for me (which is the worst for the second player)
        for piece in choices:
            best_score_for_opponent = -float('inf')

            # Simulate the second player
            for (x,y) in empty_cells:
                score = self.evaluate_move(board, x, y, piece)
                opponent_adjusted = score * PLAYER_MODIFIERS[self.opponent]

                if opponent_adjusted > best_score_for_opponent:
                    best_score_for_opponent = opponent_adjusted

            if best_score_for_opponent < best_score_for_me:
                best_score_for_me = best_score_for_opponent
                best_piece = piece

        return best_piece

    def select_position(self, board, piece):
        """
        select the best position on the board
        :param board: the original board
        :param piece: the piece which the second player choose for me
        :return: the coordinates of the best position
        """
        empty_cells = board.get_empty_cells()

        # Add "brain"
        for (x, y) in empty_cells:
            board.grid[x][y] = piece
            if board.check_winner():
                board.grid[x][y] = None
                return (x, y)
            board.grid[x][y] = None

        # Start with random place
        best_move = random.choice(empty_cells)
        best_score = -float('inf')

        # Go through all the empty cells and check which one is the best for me
        for (x,y) in empty_cells:
            score = self.evaluate_move(board, x, y, piece)
            adjusted_score = score * PLAYER_MODIFIERS[self.player]

            if adjusted_score > best_score:
                best_score = adjusted_score
                best_move = (x, y)

        return best_move

    def state_to_string(self, grid):
        """
        Covert the board to string for checking in the dict
        :param grid: the original board
        :return: the string presentation of the board
        """
        flat = []
        for row in grid:
            for cell in row:
                flat.append(int(cell) if cell is not None else -1)
        return tuple(flat)