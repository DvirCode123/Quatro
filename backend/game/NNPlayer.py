import random
import tensorflow as tf
import numpy as np

from game.Player import Player

PLAYER_1 = 0
PLAYER_2 = 1
PLAYER_MODIFIERS = {PLAYER_1: 1, PLAYER_2: -1}

class NNPlayer(Player):
    def __init__(self, model_path, player):
        super().__init__()
        print(f"Loading Neural Network from {model_path}...")
        self.model = tf.keras.models.load_model(model_path)
        self.player = player
        self.opponent = 1 - player

    def expand_cell(self, piece_id):
        if piece_id is None or piece_id == -1:
            return [0,0,0,0,1]
        piece_id = int(piece_id)
        return [
            (piece_id >> 3) & 1,
            (piece_id >> 2) & 1,
            (piece_id >> 1) & 1,
            piece_id & 1,
            0
        ]

    def board_to_features(self, grid, perspective):
        features = []
        for row in grid:
            for cell in row:
                features.extend(self.expand_cell(cell))

        features.append(perspective)
        return np.array([features])

    def evaluate_move(self, board, x, y, piece):
        """
        Evaluate a move on the board
        :param board: the original board
        :param x: the x coordinate of the piece
        :param y: the y coordinate of the piece
        :param piece: the piece
        :return: the score of the move
        """
        board.grid[x][y] = piece
        features = self.board_to_features(board.grid, self.player)
        score = self.model.predict(features, verbose=0)[0][0]
        board.grid[x][y] = None
        return score

    def evaluate_opponent_move(self, board, x, y, piece):
        """
        Evaluate a move of the opponent on the board and return its score.
        :param board: the original board
        :param x: the x coordinate of the piece
        :param y: the y coordinate of the piece
        :param piece: the piece
        :return: the score of the move
        """
        board.grid[x][y] = piece
        features = self.board_to_features(board.grid, self.opponent)
        score = self.model.predict(features, verbose=0)[0][0]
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

        best_piece = random.choice(available)
        best_score_for_me = float('inf')

        # Go through all the pieces and choose the best for me (which is the worst for the second player)
        for piece in available:
            best_score_for_opponent = -float('inf')

            # Simulate the second player
            for (x,y) in empty_cells:
                score = self.evaluate_opponent_move(board, x, y, piece)
                opponent_adjusted = score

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