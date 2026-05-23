from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict, Any

from game.Board import Board
from game.NNPlayer import NNPlayer

STATUS_ONGOING = "ongoing"
STATUS_HUMAN_WINS = "human_wins"
STATUS_AI_WINS = "ai_wins"
STATUS_DRAW = "draw"

PHASE_PLACE = "place_piece"
PHASE_SELECT = "select_piece"
PHASE_GAME_OVER = "game_over"

TURN_HUMAN = "human"
TURN_AI = "ai"

app = FastAPI(title="Quarto Game API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

print("Initializing AI Player...")
ai_player = NNPlayer("data/quarto_model.keras", player=1)


class StartGameRequest(BaseModel):
    human_starts: bool = True


class BoardStateRequest(BaseModel):
    grid: List[List[Optional[int]]]


class HumanPlaceRequest(BaseModel):
    grid: List[List[Optional[int]]]
    x: int
    y: int
    piece_id: int


class HumanSelectRequest(BaseModel):
    grid: List[List[Optional[int]]]
    chosen_piece_id: int


def get_available_pieces(grid: List[List[Optional[int]]]) -> List[int]:
    used_pieces = {cell for row in grid for cell in row if cell is not None}
    return list(set(range(16)) - used_pieces)


def build_response(
        status: str,
        phase: str,
        current_turn: str,
        grid: List[List[Optional[int]]],
        piece_to_place: Optional[int] = None,
        ai_move: Optional[Dict[str, int]] = None,
        message: Optional[str] = None
) -> Dict[str, Any]:
    response = {
        "status": status,
        "phase": phase,
        "current_turn": current_turn,
        "grid": grid,
        "available_pieces": get_available_pieces(grid),
    }

    if piece_to_place is not None:
        response["piece_to_place"] = piece_to_place
    if ai_move is not None:
        response["ai_move"] = ai_move
    if message is not None:
        response["message"] = message

    return response


def restore_board(grid: List[List[Optional[int]]]) -> Board:
    board = Board()
    board.grid = [row[:] for row in grid]
    board.available_pieces = set(get_available_pieces(grid))
    return board


@app.post("/api/game/start")
async def start_game(request: StartGameRequest):
    empty_grid = [[None for _ in range(4)] for _ in range(4)]
    board = restore_board(empty_grid)

    if request.human_starts:
        return build_response(
            status=STATUS_ONGOING,
            phase=PHASE_SELECT,
            current_turn=TURN_HUMAN,
            grid=empty_grid,
            message="Human, select a piece for the AI."
        )
    else:
        first_piece = ai_player.select_piece(board)
        return build_response(
            status=STATUS_ONGOING,
            phase=PHASE_PLACE,
            current_turn=TURN_HUMAN,
            grid=empty_grid,
            piece_to_place=int(first_piece),
            message="AI selected a piece for you to place."
        )


@app.post("/api/player/place")
async def player_place(request: HumanPlaceRequest):
    board = restore_board(request.grid)

    success = board.place_piece(request.piece_id, request.x, request.y)
    if not success:
        raise HTTPException(status_code=400, detail="Illegal move")

    if board.check_winner():
        return build_response(STATUS_HUMAN_WINS, PHASE_GAME_OVER, TURN_HUMAN, board.grid)

    if board.is_full():
        return build_response(STATUS_DRAW, PHASE_GAME_OVER, TURN_HUMAN, board.grid)

    return build_response(STATUS_ONGOING, PHASE_SELECT, TURN_HUMAN, board.grid)


@app.post("/api/ai/play-turn")
async def ai_play_turn(request: HumanSelectRequest):
    print("--- AI RECEIVED BOARD FROM REACT ---")
    for row in request.grid:
        print(row)
    print(f"Human gave AI piece ID: {request.chosen_piece_id}")
    board = restore_board(request.grid)

    ai_x, ai_y = ai_player.select_position(board, request.chosen_piece_id)
    board.place_piece(request.chosen_piece_id, ai_x, ai_y)
    ai_move_info = {"x": ai_x, "y": ai_y}

    if board.check_winner():
        return build_response(STATUS_AI_WINS, PHASE_GAME_OVER, TURN_AI, board.grid, ai_move=ai_move_info)

    if board.is_full():
        return build_response(STATUS_DRAW, PHASE_GAME_OVER, TURN_AI, board.grid, ai_move=ai_move_info)

    next_piece = ai_player.select_piece(board)

    return build_response(
        status=STATUS_ONGOING,
        phase=PHASE_PLACE,
        current_turn=TURN_HUMAN,
        grid=board.grid,
        ai_move=ai_move_info,
        piece_to_place=int(next_piece)
    )