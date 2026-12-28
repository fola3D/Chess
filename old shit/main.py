from Py.chess import checkers, player

pawn = [
    [],
    []
]
game = player.Chessboard()
selected_piece = [{},"", 0]
def new_game():
    del game
    global game
    game = player.Chessboard()
    pawn = [
        [],
        []
    ]
    # a pience can only be selected if someone wants to capture the selected piece,
    # or if one wants to start moving a pinece
def piece_selected(side, piece_type, piece_id):
    global selected_piece
    if selected_piece[2] == 0:
        selected_piece = [side, piece_type, piece_id]
        return
    else:
        moving_piece_side, moving_piece_type, moving_piece_id = selected_piece
        old_pos = moving_piece_side[moving_piece_type][moving_piece_id]
        new_pos = side[piece_type][piece_id]
        if not checkers.check_move(old_pos, new_pos, moving_piece_type):
            return
        else:
            pass

    if side == "white":
        side = game.white
    else:
        side = game.black
    checkers.check_check()
    checkers.check_checkmate()
    if piece_type == "pawn":
        game.move_piece(side)
def move_n_update():
    pass