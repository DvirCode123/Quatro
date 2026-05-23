import React from 'react';

import './GameScreen.css';
import logo from '../../assests/logo.png';

import GameBoard from './GameBoard';
import PlayerCard from './PlayerCard';
import AvailablePiecesCarousel from './AvailablePiecesCarousel';
import Piece from './Piece';

import { buildPieces, buildPiece } from '../../utils/pieceUtils';
import { GAME_PHASES, GAME_STATUS } from "../../utils/gameConstants";
import { useQuartoGame } from "../../hooks/useQuartoGame";

const GameScreen = ({ playerName }) => {
    const {
        gameState,
        loading,
        error,
        handleCellClick,
        handlePieceSelect
    } = useQuartoGame(false);

    const pieces = buildPieces(gameState.available_pieces);

    let instructionText = "";
    if (gameState.status === GAME_STATUS.ONGOING) {
        if (gameState.phase === GAME_PHASES.PLACE) {
            instructionText = "Your turn: Place the piece on the board!";
        } else if (gameState.phase === GAME_PHASES.SELECT) {
            instructionText = "Your turn: Select a piece for the AI.";
        }
    } else {
        instructionText = `Game Over: ${gameState.status}`;
    }

    return (
        <div className="game-screen">
            <img src={logo} alt="logo" className="top-logo" />

            <div className="instruction-banner">
                <h3>{instructionText}</h3>
                {error && <p className="error-text">{error}</p>}
                {loading && <p className="loading-text">Thinking...</p>}
            </div>

            <div className="middle-layout">
                <div className="board-and-piece-area">
                    {gameState.piece_to_place !== null && gameState.piece_to_place !== undefined && (
                        <div className="holding-piece">
                            <p>Piece in Hand:</p>
                            <Piece piece={buildPiece(gameState.piece_to_place)} />
                        </div>
                    )}

                    <GameBoard
                        grid={gameState.grid}
                        onCellClick={handleCellClick}
                        isPlacePhase={gameState.phase === GAME_PHASES.PLACE}
                    />
                </div>

                <PlayerCard
                    type="player"
                    name={playerName}
                    active={gameState.current_turn === "human"}
                />
            </div>

            <AvailablePiecesCarousel
                pieces={pieces}
                onPieceSelect={handlePieceSelect}
                isSelectPhase={gameState.phase === GAME_PHASES.SELECT}
            />

        </div>
    );
};

export default GameScreen;