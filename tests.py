import unittest
from game.Board import Board

class TestQuartoGame(unittest.TestCase):
    def setUp(self):
        self.board = Board()

    def test_empty_cells(self):
        for row in self.board.grid:
            for col in row:
                self.assertIsNone(col)

        self.assertEqual(len(self.board.available_pieces), 16)

    def test_place_pieces(self):
        res = self.board.place_piece(0,0,0)
        self.assertTrue(res)
        self.assertEqual(self.board.grid[0][0], 0)
        self.assertNotIn(0,self.board.available_pieces)

    def test_place_piece_invalid_occupied(self):
        self.board.place_piece(0, 1, 1)
        res = self.board.place_piece(1, 1, 1)
        self.assertFalse(res)

    def test_horizontal_win(self):
        self.board.place_piece(0, 0, 0)
        self.board.place_piece(2, 0, 1)
        self.board.place_piece(4, 0, 2)
        self.board.place_piece(6, 0, 3)
        self.assertTrue(self.board.check_winner())

    def test_vertical_win(self):
        self.board.place_piece(4, 0, 0)
        self.board.place_piece(5, 1, 0)
        self.board.place_piece(6, 2, 0)
        self.board.place_piece(7, 3, 0)
        self.assertTrue(self.board.check_winner())

    def test_diagonal_win(self):
        self.board.place_piece(2, 0, 0)
        self.board.place_piece(3, 1, 1)
        self.board.place_piece(6, 2, 2)
        self.board.place_piece(7, 3, 3)
        self.assertTrue(self.board.check_winner())

    def test_no_win_yet(self):
        self.board.place_piece(0, 0, 0)
        self.board.place_piece(15, 0, 1)
        self.assertFalse(self.board.check_winner())

    def test_draw_condition(self):
        for i in range(16):
            self.board.place_piece(i, i // 4, i % 4)
        self.assertTrue(self.board.is_full())

if __name__ == '__main__':
    unittest.main()