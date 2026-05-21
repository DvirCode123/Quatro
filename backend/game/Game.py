from game.Board import Board


class Game:
    def __init__(self, player1, player2):
        self.board = Board()
        self.players = [player1, player2]
        self.current_player = 0
        self.history = []

    def play_game(self):
        """
        Play the game between two players
        Returns:
            (int, list): The index of the player who won or -1 if draw and list of the history
        """
        piece = self.players[self.current_player].select_piece(self.board)
        self.current_player = (self.current_player + 1) % 2

        while True:
            player = self.players[self.current_player]
            x,y = player.select_position(self.board, piece)

            if not self.board.place_piece(piece,x,y):
                print(f"Illegal move by player {self.current_player} at {x},{y}")
                return 1-self.current_player, self.history

            current_state = tuple(tuple(row) for row in self.board.grid)
            self.history.append(current_state)

            if self.board.check_winner():
                return self.current_player, self.history

            if self.board.is_full():
                return -1, self.history

            piece = self.players[self.current_player].select_piece(self.board)
            self.current_player = (self.current_player + 1) % 2