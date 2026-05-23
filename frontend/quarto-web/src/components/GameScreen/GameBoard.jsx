import React from 'react';
import './GameBoard.css';
import Piece from './Piece';
import { buildPiece } from '../../utils/pieceUtils';

const GameBoard = ({ grid, onCellClick, isPlacePhase }) => {
    return (
        <div className="board-wrapper">
            <div className={`game-board ${isPlacePhase ? 'active-board' : ''}`}>
                {grid.map((row, rowIndex) => (
                    row.map((cellValue, colIndex) => {
                        const isLight = (rowIndex + colIndex) % 2 === 0;

                        return (
                            <div
                                key={`${rowIndex}-${colIndex}`}
                                className={`board-cell ${isLight ? 'light' : 'dark'} ${isPlacePhase && cellValue === null ? 'clickable' : ''}`}
                                onClick={() => onCellClick(rowIndex, colIndex)}
                            >
                                {cellValue !== null && (
                                    <Piece piece={buildPiece(cellValue)} />
                                )}
                            </div>
                        );
                    })
                ))}
            </div>
        </div>
    );
};

export default GameBoard;