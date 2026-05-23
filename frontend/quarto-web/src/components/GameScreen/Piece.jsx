import React from 'react';
import './Piece.css';

const Piece = ({ piece, onClick, isSelectable }) => {
    const { id, tall, dark, square, hollow } = piece;

    return (
        <div
            className={`piece-container ${isSelectable ? 'selectable' : 'disabled'}`}
            onClick={() => onClick && onClick(id)}
        >
            <div className={`piece ${tall ? 'tall' : 'short'} ${dark ? 'dark-piece' : 'light-piece'} ${square ? 'square' : 'circle'}`}>
                {hollow && <div className="piece-hole"></div>}
            </div>
        </div>
    );
};

export default Piece;