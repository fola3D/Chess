class Chessboard:
    def __init__(self):
        self.white = {
            "king": 41,
            "queen": 33,
            "rook": {
                1: 1,
                2: 65
            },
            "knight": {
                1: 9,
                2: 49
            },
            "bishop": {
                1: 17,
                2: 41
            },
            "pawn": {
                1: 2,
                2: 10,
                3: 18,
                4: 26,
                5: 34,
                6: 42,
                7: 50,
                8: 58
            }
        }
        self.black = {
            "king": [41],
            "queen": [33],
            "rook": [
                1,65
            ],
            "knight": [
                9,49
            ],
            "bishop": [
                17,41
            ],
            "pawn": [
                2,10,18,26,34,42,50,58
            ]
        }
    def move_piece(self, side, piece_type, piece_id, new_pos):
        if side == "white":
            self.white[piece_type][piece_id] = new_pos
        else:
            self.black[piece_type][piece_id] = new_pos
        return 0 #good move

    def promote_piece(self, side, old_piece_type, old_piece_id, new_piece_type):
        pass
    def del_piece(self, side, piece_type, piece_id):
        self.side[piece_type][piece_id] = 0
class Piece:
    pass