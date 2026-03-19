import tensorflow as tf
import numpy as np
import pandas as pd
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.optimizers import Adam

def normalize_data():
    print("Loading data...")
    df = pd.read_csv("data/quarto_game_dict.csv")

    # Get the first 16 columns which present the board
    x = df.iloc[:, :16].values

    # Get the avg columns which present the score of the board
    y = df['avg_score'].values

    # Normalize the data for range of 0 to 1
    scaler = MinMaxScaler(feature_range=(0, 1))
    x_normalized = scaler.fit_transform(x)

    # Split the data for train and test values
    x_train, x_test, y_tain, y_test = train_test_split(
        x_normalized, y, test_size=0.2, random_state=42
    )

    print(f"Training on {len(x_train)} samples, validating on {len(x_test)} samples.")

    return x_train, x_test, y_train, y_test

def train_model(x_train, x_test, y_train, y_test):
    pass

if __name__ == "__main__":
    x_train, x_test, y_train, y_test = normalize_data()
