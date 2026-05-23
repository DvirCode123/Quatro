import React, { useState } from 'react';
import './AvailablePiecesCarousel.css';
import 'bootstrap-icons/font/bootstrap-icons.css';

import Piece from './Piece';

const AvailablePiecesCarousel = ({ pieces, onPieceSelect, isSelectPhase }) => {
    const [startIndex, setStartIndex] = useState(0);
    const visiblePieces = pieces.slice(startIndex, startIndex + 6);

    const moveLeft = () => {
        if (startIndex > 0) {
            setStartIndex(startIndex - 1);
        }
    };

    const moveRight = () => {
        if (startIndex < pieces.length - 6) {
            setStartIndex(startIndex + 1);
        }
    };

    return (
        <div className={`carousel-wrapper ${isSelectPhase ? 'active-carousel' : ''}`}>
            <div className="carousel-top">

                <h2>Available Pieces</h2>

            </div>

            <div className="carousel-content">

                <button
                    className="arrow-btn"
                    onClick={moveLeft}
                >
                    <i className="bi bi-chevron-left"></i>
                </button>

                <div className="pieces-row">

                    {visiblePieces.map(piece => (
                        <Piece
                            key={piece.id}
                            piece={piece}
                            onClick={onPieceSelect}
                            isSelectable={isSelectPhase}
                        />
                    ))}

                </div>

                <button
                    className="arrow-btn"
                    onClick={moveRight}
                >
                    <i className="bi bi-chevron-right"></i>
                </button>

            </div>

        </div>
    );
};

export default AvailablePiecesCarousel;