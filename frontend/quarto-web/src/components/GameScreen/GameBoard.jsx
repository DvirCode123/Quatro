import React from 'react';
import './GameBoard.css';

const GameBoard = () => {

    const cells = Array(16).fill(null);

    return (
        <div className="board-wrapper">

            <div className="game-board">

                {cells.map((_, index) => (
                    <div
                        key={index}
                        className={`board-cell ${index % 2 === 0 ? 'light' : 'dark'}`}
                    >
                    </div>
                ))}

            </div>

        </div>
    );
};

export default GameBoard;