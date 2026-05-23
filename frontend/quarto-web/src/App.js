import React, { useState } from 'react';
import './App.css';

import HomeScreen from './components/HomeScreen/HomeScreen';
import GameScreen from './components/GameScreen/GameScreen';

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
            <GameScreen playerName={playerName} />
        )}
      </div>
  );
}

export default App;