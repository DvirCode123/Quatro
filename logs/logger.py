import csv
import os
from datetime import datetime

def log_experiment(experiment_name, gamma, reward_win, reward_loss, epsilon, win_rate, notes=""):
    """
    Logs the hyperparameters and results of a  learning experiment to a CSV file.
    Args:
        experiment_name (str): A unique identifier for the current run.
        gamma (float): The discount factor used for backpropagation.
        reward_win (float): The reward value assigned for a winning state.
        reward_loss (float): The penalty value assigned for a losing state.
        epsilon (float): The exploration rate (if applicable) used during training.
        win_rate (float): The final win percentage achieved by the agent.
        notes (str, optional): Additional context or observations about the run.
    """

    log_file = "logs/experiments_log.csv"
    file_exists = os.path.isfile(log_file)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        with open(log_file, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)

            if not file_exists:
                writer.writerow([
                    "Timestamp", "Experiment_Name", "Gamma", "Win_Reward",
                    "Loss_Reward", "Epsilon", "Win_Rate(%)", "Notes"
                ])

            writer.writerow([
                timestamp,
                experiment_name,
                gamma,
                reward_win,
                reward_loss,
                epsilon,
                f"{win_rate:.2f}%",
                notes
            ])
        print(f"Experiment '{experiment_name}' logged successfully.")

    except IOError as e:
        print(f"Error writing to log file: {e}")