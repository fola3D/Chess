lazy import parts

board = [
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0]
]

MAX_X_AND_Y_VALUE = 7



def make_normal_chess_game():
    pass


def get_piece(x, y):
    results = board[y][x]
    if results != 0:
        return results
    else:
        return None


def make_piece(x, y, side="white", piece_type=parts.Pawn):
    board[y][x] = piece_type(x, y, side)


def make_pawn_row():  #TODO
    pass

def force_move_piece(old_x,old_y,new_x,new_y):
    board[new_y][new_x] = board[old_y][old_x]
    remove_piece(old_x, old_y)

def remove_piece(x, y):
    board[y][x] = 0
