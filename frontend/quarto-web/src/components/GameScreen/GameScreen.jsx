import React, { useState } from 'react';

import './GameScreen.css';

import logo from '../../assests/logo.png';

import GameBoard from './GameBoard';
import PlayerCard from './PlayerCard';
import AvailablePiecesCarousel from './AvailablePiecesCarousel';

const GameScreen = ({ playerName }) => {

    const [currentTurn, setCurrentTurn] = useState("player");

    const pieces = [];

    for (let i = 0; i < 16; i++) {
        pieces.push({
            id: i,
            tall: (i & 1) !== 0,
            dark: (i & 2) !== 0,
            square: (i & 4) !== 0,
            hollow: (i & 8) !== 0,
        });
    }

    return (
        <div className="game-screen">

            <img src={logo} alt="logo" className="top-logo" />

            <div className="middle-layout">

                <PlayerCard
                    type="robot"
                    name="Quarto AI"
                    active={currentTurn === "ai"}
                />

                <GameBoard />

                <PlayerCard
                    type="player"
                    name={playerName}
                    active={currentTurn === "player"}
                />

            </div>

            <AvailablePiecesCarousel pieces={pieces} />

        </div>
    );
};

export default GameScreen;