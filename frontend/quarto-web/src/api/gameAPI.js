import request from "./client";

export async function startGame(humanStarts = true) {
    return request("/game/start", {
        method: "POST",

        body: JSON.stringify({
            human_starts: humanStarts,
        }),
    });
}

export async function placePiece(grid, x, y, pieceId) {
    return request("/player/place", {
        method: "POST",

        body: JSON.stringify({
            grid,
            x,
            y,
            piece_id: pieceId,
        }),
    });
}

export async function playAITurn(grid, chosenPieceId) {
    return request("/ai/play-turn", {
        method: "POST",

        body: JSON.stringify({
            grid,
            chosen_piece_id: chosenPieceId,
        }),
    });
}