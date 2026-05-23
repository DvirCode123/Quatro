import React from 'react';

import './GameScreen.css';
import logo from '../../assests/logo.png';

import GameBoard from './GameBoard';
import PlayerCard from './PlayerCard';
import AvailablePiecesCarousel from './AvailablePiecesCarousel';
import Piece from './Piece';
import Toast from "../Toast/Toast";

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
            <div className="top-bar">
                <img src={logo} alt="logo" className="top-logo" />
            </div>

            {loading && (
                <div className="board-loading-overlay">
                    <div className="thinking-spinner"></div>
                    <p>AI Thinking...</p>
                </div>
            )}

            <Toast
                text={loading ? "AI is thinking..." : error || instructionText}
                type={
                    error
                        ? "error"
                        : gameState.status === GAME_STATUS.ONGOING
                            ? "info"
                            : "success"
                }
            />

            <div className="current-piece-panel">
                <p>
                    {gameState.phase === GAME_PHASES.PLACE
                        ? "Piece To Place"
                        : "Waiting for Selection"}
                </p>

                {gameState.phase === GAME_PHASES.PLACE && gameState.piece_to_place !== null ? (
                    <Piece piece={buildPiece(gameState.piece_to_place)} />
                ) : (
                    <div className="piece-placeholder">
                        <i className="bi bi-question-lg"></i>
                    </div>
                )}
            </div>

            <div className="middle-layout">

                <PlayerCard
                    type="robot"
                    name="Quarto AI"
                    active={gameState.current_turn === "ai"}
                />

                <div className="board-and-piece-area">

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