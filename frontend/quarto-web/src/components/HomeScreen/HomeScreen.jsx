import React, { useState } from 'react';
import logo from '../../assests/logo.png'
import './HomeScreen.css';

const HomeScreen = ({ onStart }) => {
    const [nameInput, setNameInput] = useState("");

    const handleSubmit = (e) => {
        e.preventDefault();
        if (nameInput.trim()) {
            onStart(nameInput);
        }
    };

    return (
        <div className="home-screen">
            <img src={logo} alt="logo" className="logo"/>
            <p>Can you beat the machine?</p>

            <form onSubmit={handleSubmit} className="login-form">
                <input
                    type="text"
                    placeholder="Enter your name..."
                    value={nameInput}
                    onChange={(e) => setNameInput(e.target.value)}
                    required
                />
                <button type="submit">Play vs AI</button>
            </form>
        </div>
    );
};

export default HomeScreen;