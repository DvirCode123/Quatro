# Class to represent piece on the game
class Piece:
    def __init__(self, color, tall, square, hollow):
        self.color = color # 0 or 1
        self.tall = tall # 0 or 1
        self.square = square # 0 or 1
        self.hollow = hollow # 0 or 1
        self.id = (color << 3) | (tall << 2) | (square << 1) | hollow # unique ID in the range of 0 - 16 based on the features

    def get_feature(self):
        return [self.color, self.tall, self.square, self.hollow, self.id]