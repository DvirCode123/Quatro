import csv
import os
from game.Game import Game
from game.RandomPlayer import RandomPlayer

# Result classification
AGENT_WIN = 0
AGENT_LOSS = 1
DRAW = -1

# Reinforcement Learning parameters
WIN_REWARD = 1.0    # Reward when the agent wins
DRAW_REWARD = 0    # Neutral reward for a draw
LOSS_REWARD = -1.0  # Penalty when the agent loses
GAMMA = 0.98         # Discount factor: gives more weight to moves closer to the end

class Tournament:
    """
        Manages a series of games to generate a dataset of board states and their values.
        This class runs multiple simulations between two RandomPlayers, records
        the game history, and calculates a discounted reward for each board state.
    """

    def __init__(self):
        """
            Initializes the tournament with players and statistics tracking.
        """

        self.player1 = RandomPlayer()
        self.player2 = RandomPlayer()

        # games_dict: Maps a board state (tuple) to [total_score, visit_count]
        self.games_dict = {}
        self.stats = {AGENT_WIN: 0, AGENT_LOSS: 0, DRAW: 0}

    def state_to_string(self, board_grid):
        """
            Flattens a 4x4 board grid into a single tuple.
            Args:
                board_grid (List[List]): The 4x4 game board.
            Returns:
                Tuple[int, ...]: A flat representation of the board, using -1 for empty cells.
        """

        flat = []
        for row in board_grid:
            for cell in row:
                flat.append(cell if cell is not None else -1)
        return tuple(flat)

    def update_games_dict(self, history, winner):
        """
            Processes game history and updates the value of each state via backpropagation.
            Assigns a score to each move in the game history. The closer a move is
            to the winning state, the more credit/blame it receives.

            Args:
                history (List): List of board states recorded during a single game.
                winner (int): The result of the game (AGENT_WIN, AGENT_LOSS, or DRAW).
        """

        if winner == AGENT_WIN:
            base_reward = WIN_REWARD
        elif winner == AGENT_LOSS:
            base_reward = LOSS_REWARD
        else:
            base_reward = DRAW_REWARD

        current_reward = base_reward
        current_turn = winner if winner != DRAW else 0

        # Backpropagate through the game history (most recent state first)
        for state in reversed(history):
            state_str = self.state_to_string(state)
            state_with_turn = (current_turn,) + state_str

            if state_with_turn not in self.games_dict:
                self.games_dict[state_with_turn] = [0.0, 0]

            self.games_dict[state_with_turn][0] += current_reward
            self.games_dict[state_with_turn][1] += 1

            # Apply discount factor (Gamma) for earlier states
            current_reward *= -GAMMA
            current_turn = (1 - current_turn) % 2

    def play_games(self, count):
        """
            Executes the specified number of games and saves the results.

            Args:
                count (int): Number of games to play.
        """
        print(f"Starting Quarto tournament: {count} games...")

        # Ensure data directory exists
        if not os.path.exists('data'):
            os.makedirs('data')

        for i in range(count):
            game = Game(self.player1, self.player2)
            winner, history = game.play_game()

            # Record game statistics
            self.stats[winner] += 1

            # Update state-value dictionary using the game history
            self.update_games_dict(history, winner)

            # Progress logging every 10,000 games
            if (i + 1) % 10000 == 0:
                print(f"  ... completed {i + 1}/{count} games")

        # Finalize by saving the data to a CSV file
        self.save_to_csv("data/quarto_game_dict.csv")
        self.print_results()

    def save_to_csv(self, filename):
        """
            Writes the collected state-value data into a CSV file.
            Args:
                filename (str): The path/name of the file to be saved.
        """

        print(f"Saving {len(self.games_dict)} states to {filename}...")
        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)

            # Create CSV headers (cell_0 to cell_15, average score, and visit count)
            headers = ["perspective"] + [f"cell_{i}" for i in range(16)] + ["avg_score", "count"]
            writer.writerow(headers)

            for state_tuple, (total_score, count) in self.games_dict.items():
                # Calculate average value for each state
                avg_score = total_score / count
                row = list(state_tuple) + [f"{avg_score:.4f}", count]
                writer.writerow(row)

    def print_results(self):
        """Prints a summary of the tournament performance and data discovery."""
        total = sum(self.stats.values())
        print("\n--- Tournament Results ---")
        print(f"Total Games: {total}")
        print(f"Player 1 Wins: {self.stats[0]} ({self.stats[0] / total:.2%})")
        print(f"Player 2 Wins: {self.stats[1]} ({self.stats[1] / total:.2%})")
        print(f"Draws: {self.stats[-1]} ({self.stats[-1] / total:.2%})")
        print(f"Unique states discovered: {len(self.games_dict)}")


if __name__ == "__main__":
    t = Tournament()
    t.play_games(100000)