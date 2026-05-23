export function buildPiece(pieceId) {
    return {
        id: pieceId,
        tall: (pieceId & 1) !== 0,
        dark: (pieceId & 2) !== 0,
        square: (pieceId & 4) !== 0,
        hollow: (pieceId & 8) !== 0,
    };
}

export function buildPieces(pieceIds) {
    return pieceIds.map(buildPiece);
}