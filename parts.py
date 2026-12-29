#This class tracks the piece's location
import chessboard, checkers

captured_pieces = []


class Piece:
    def __init__(self, x, y, side):
        self.x = x
        self.y = y
        self.side = side

#the classes below track how the piece can move
class Pawn(Piece):
    by_enpassant = False
    move_be_two = True

    def move(self):
        pass

    def capture(self):
        pass

class Knight(Piece):
    def move(self):
        pass

    def capture(self):
        pass

class Rook(Piece):
    def move(self, new_x, new_y):
        #print("I ran")
        #TODO else if for castling
        if self.x == new_x or self.y == new_y:
            blocking_piece = checkers.find_objections(self.x, self.y, new_x, new_y)
            if blocking_piece == (new_x, new_y):
                capture(self.x, self.y, blocking_piece[0], blocking_piece[1])
                self.x , self.y = new_x , new_y
                return None
            elif blocking_piece is None:
                chessboard.force_move_piece(self.x, self.y, new_x, new_y)
                #chessboard.get_piece(self.x, self.y).move(new_x, new_y) hehe funny recursion
                self.x, self.y = new_x, new_y
                return None
        #elif castle:

        return "bad move"

class Bishop(Piece):
    def move(self, new_x, new_y):
        #print("I ran")
        directions = checkers.find_direction(self.x, self.y, new_x, new_x)
        if directions["line"] == "diagon":
            vert_goes_by = 1
            hort_goes_by = 1
            if directions["vert_direct"] == "down":
                vert_goes_by = -1
            if directions["hort_direct"] == "left":
                hort_goes_by = -1
            # print(f"{vert_goes_by}, {hort_goes_by}")
            valid_move = False
            for x, y in zip(range(new_x - hort_goes_by, self.x - hort_goes_by, -hort_goes_by),
                            range(new_y - vert_goes_by, self.y - vert_goes_by, -vert_goes_by)):
                # print(f"({x},{y})")
                if (x, y) == (self.x, self.y):
                    valid_move = True
                    break
                """elif (x == self.x or y == self.y) or (x > chessboard.MAX_X_AND_Y_VALUE or y > chessboard.MAX_X_AND_Y_VALUE):
                    valid_move = False
                    break"""
            if valid_move:
                blocking_piece = checkers.find_objections(self.x, self.y, new_x, new_y)
                if blocking_piece == (new_x, new_y):
                    capture(self.x, self.y, blocking_piece[0], blocking_piece[1])
                self.x, self.y = new_x, new_y
                return None
        return "bad move"

class Queen(Rook, Bishop):
    def move(self, new_x, new_y):
        #print("I ran")
        cross_results = Rook.move(self, new_x, new_y)
        diagonal_results = Bishop.move(self, new_x, new_y)
        #print(cross_results, diagonal_results)
        if cross_results != "bad move" or diagonal_results != "bad move":
            return None
        else:
            return "bad move"

class King(Piece):
    def move(self):
        pass

    def capture(self):
        pass

def capture(old_x, old_y, new_x, new_y):
    captured_pieces.append(chessboard.get_piece(new_x, new_y))
    chessboard.force_move_piece(old_x, old_y, new_x, new_y)

#TODO consider making a class for movements.ie, diagonals, hort and vert, etc.
#instead of every path leading to a return of a value, just make it default by putting at end of code
