from game.Game import Game
from game.RandomPlayer import RandomPlayer
from game.NNPlayer import NNPlayer
from game.SmartPlayer import SmartPlayer

player1 = NNPlayer("data/quarto_model.keras", player=0)
player2 = RandomPlayer()

game = Game(player1, player2)
winner, history = game.play_game()
print(f"Winner is: {winner}")