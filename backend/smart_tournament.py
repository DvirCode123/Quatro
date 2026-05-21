import csv
from game.Game import Game
from game.RandomPlayer import RandomPlayer
from game.SmartPlayer import SmartPlayer
from logs.logger import log_experiment

# Result classification
AGENT_WIN = 0
AGENT_LOSS = 1
DRAW = -1

def load_games(path):
    game_dict = {}
    print(f"Loading data from {path}...")
    try:
        with open(path, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                perspective = int(row[0])
                board_tuple = tuple(int(cell) for cell in row[1:17])
                state_tuple = (perspective,) + board_tuple
                avg_score = float(row[17])
                count = int(row[18])
                game_dict[state_tuple] = [avg_score, count]

        print(f"Loaded {len(game_dict)} unique states successfully.")
    except FileNotFoundError:
        print(f"Error: {path} not found. Please run the random tournament first.")
    return game_dict

class SmartTournament:
    def __init__(self, game_dict):
        self.player1 = SmartPlayer(game_dict, player=0)
        self.player2 = RandomPlayer()
        self.stats = {AGENT_WIN: 0, AGENT_LOSS: 0, DRAW: 0}

    def play_game(self, count):
        print(f"\nStarting Smart Tournament: {count} games...")

        for i in range(count):
            game = Game(self.player1, self.player2)
            winner, history = game.play_game()
            self.stats[winner] += 1

            if (i + 1) % 100 == 0:
                print(f"  ... completed {i + 1}/{count} games")

        self.print_results()

    def print_results(self):
        total = sum(self.stats.values())
        smart_wins = self.stats[0]
        random_wins = self.stats[1]
        draws = self.stats[-1]

        print("\n--- Smart Tournament Results ---")
        print(f"Smart Player Wins: {smart_wins} ({smart_wins / total:.2%})")
        print(f"Random Player Wins: {random_wins} ({random_wins / total:.2%})")
        print(f"Draws: {draws} ({draws / total:.2%})")

        win_rate = (smart_wins / total) * 100
        log_experiment("Smart(1.0) vs Random", 0.98, 1.0, -1, 0, win_rate)


if __name__ == "__main__":
    dict_data = load_games("data/quarto_game_dict.csv")

    if dict_data:
        tournament = SmartTournament(dict_data)
        tournament.play_game(1000)