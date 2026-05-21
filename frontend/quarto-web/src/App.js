import React, { useState } from 'react';
import './App.css';

import HomeScreen from './components/HomeScreen/HomeScreen';

function App() {
  const [playerName, setPlayerName] = useState("");
  const [gameStarted, setGameStarted] = useState(false);

  const handleStartGame = (name) => {
    setPlayerName(name);
    setGameStarted(true);
  };

  return (
      <div className="App">
        {!gameStarted ? (
            <HomeScreen onStart={handleStartGame} />
        ) : (
            <div className="game-screen">
              <h1>Welcome, {playerName} 👋</h1>
              <p>The Quarto battle begins.</p>

              <div className="game-placeholder">
              </div>
            </div>
        )}
      </div>
  );
}

export default App;