import React from 'react';

import 'bootstrap-icons/font/bootstrap-icons.css';

import './PlayerCard.css';

const PlayerCard = ({ type, name, active }) => {

    return (
        <div className={`player-card ${active ? 'active' : ''}`}>

            <div className="avatar-circle">
                {type === "robot" ? (
                    <i className="bi bi-robot"></i>
                ) : (
                    <i className="bi bi-person-fill"></i>
                )}
            </div>

            <h2>{name}</h2>

            <p>
                {type === "robot" ? "Artificial Intelligence" : "Human Player"}
            </p>

        </div>
    );
};

export default PlayerCard;