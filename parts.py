#This class tracks the piece's location
import chessboard, checkers

captured_pieces = []


class Piece:
    def __init__(self, x, y, side):
        self.x = x
        self.y = y
        self.side = side


#the classes below track how the piece can move
class King(Piece):
    def move(self):
        pass

    def capture(self):
        pass


class Queen(Piece):
    move_range = []

    def move(self, new_x, new_y):
        self.x = new_x
        self.y = new_y

    def capture(self):
        pass


class Knight(Piece):
    def move(self):
        pass

    def capture(self):
        pass


class Rook(Piece):
    def move(self, new_x, new_y):
        #TODO else if for castling
        if self.x == new_x or self.y == new_y:
            blocking_piece = checkers.find_objections(self.x, self.y, new_x, new_y)
            if blocking_piece == [self.x, self.y]:
                capture(blocking_piece[0], blocking_piece[1])
                return None
            elif blocking_piece is None:
                chessboard.force_move_piece(self.x,self.y,new_x,new_y)
                #chessboard.get_piece(self.x, self.y).move(new_x, new_y) hehe funny recursion
                return None
            else:
                return "bad move"
        #elif castle:

        else:
            return "bad move"

    def capture(self, x, y):
        pass

#TODO. make caputer for bishop
class Bishop(Piece):
    def move(self, new_x,new_y):
        directions = checkers.find_direction(self.x,self.y,new_x,new_x)
        if directions["line"] == "diagon":
            vert_goes_by = 1
            hort_goes_by = 1
            if directions["vert"] == "down":
                vert_goes_by = -1
            if directions["hort"] == "left":
                hort_goes_by = -1
            # print(f"{vert_goes_by}, {hort_goes_by}")
            """for x, y in zip(range(old_x + hort_goes_by, new_x + hort_goes_by, hort_goes_by),
                            range(old_y + vert_goes_by, new_y + vert_goes_by, vert_goes_by)):
                # print(f"({x},{y})")
                if chessboard.get_piece(x, y) is not None:
                    return x, y
            return None"""
    def capture(self):
        pass


class Pawn(Piece):
    by_enpassant = False
    move_be_two = True

    def move(self):
        pass

    def capture(self):
        pass


def capture(old_x, old_y, new_x, new_y):
    captured_pieces.append(chessboard.get_piece(new_x, new_y))
    chessboard.force_move_piece(old_x, old_y, new_x, new_y)

#TODO consider making a class for movements.ie, diagonals, hort and verts, etc.
