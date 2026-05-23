export function buildPiece(pieceId) {
    return {
        id: pieceId,
        dark: ((pieceId >> 3) & 1) !== 0,
        tall: ((pieceId >> 2) & 1) !== 0,
        square: ((pieceId >> 1) & 1) !== 0,
        hollow: (pieceId & 1) !== 0,
    };
}

export function buildPieces(pieceIds) {
    return pieceIds.map(buildPiece);
}