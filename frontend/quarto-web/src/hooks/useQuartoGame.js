import { useState, useCallback, useEffect } from 'react';
import { startGame, placePiece, playAITurn } from '../api/gameAPI';
import { GAME_PHASES } from '../utils/gameConstants';

export const useQuartoGame = (humanStarts = false) => {
    const [gameState, setGameState] = useState({
        status: null,
        phase: null,
        current_turn: null,
        grid: Array(4).fill(Array(4).fill(null)),
        available_pieces: [],
        piece_to_place: null,
        ai_move: null,
        message: "",
    });

    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    const initGame = useCallback(async () => {
        setLoading(true);
        setError(null);
        try {
            const data = await startGame(humanStarts);
            setGameState(data);
        } catch (err) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    }, [humanStarts]);

    useEffect(() => {
        initGame();
    }, [initGame]);

    const handleCellClick = async (x, y) => {
        if (gameState.phase !== GAME_PHASES.PLACE || loading) return;

        setLoading(true);
        setError(null);
        try {
            const data = await placePiece(gameState.grid, x, y, gameState.piece_to_place);
            setGameState(data);
        } catch (err) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    };

    const handlePieceSelect = async (pieceId) => {
        if (gameState.phase !== GAME_PHASES.SELECT || loading) return;

        setLoading(true);
        setError(null);
        try {
            const data = await playAITurn(gameState.grid, pieceId);
            setGameState(data);
        } catch (err) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    };

    return {
        gameState,
        loading,
        error,
        handleCellClick,
        handlePieceSelect
    };
}