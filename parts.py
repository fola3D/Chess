import chessboard, checkers

captured_pieces = []

#This class tracks the piece's location
class Piece:
    def __init__(self, x, y, side):
        self.x = x
        self.y = y
        self.side = side


#the classes below track how the piece can move
class Pawn(Piece):

    def __init__(self, x, y, side):
        self.by_enpassant = False
        self.move_be_two = True
        self.y_axis_movement = 1 if side == "White" else -1
        super().__init__(x, y, side)
    def move(self, new_x, new_y):
        if self.by_enpassant:
            self.by_enpassant = False
        new_square = chessboard.get_piece(new_x, new_y)
        square_empty = True if new_square is None else False
        move_on_same_file = self.x == new_x
        results = "good move"
        cap_to_right = new_x - 1 == self.x
        cap_to_left = new_x + 1 == self.x
        can_cap = cap_to_left or cap_to_right
        #print(f
        """
        DEBUG
        y_axis_movement: {self.y_axis_movement}
        move_on_same_file: {move_on_same_file}
        cond 1: {new_y == self.y + self.y_axis_movement}
        cond 2: {new_y == self.y + self.y_axis_movement * 2}
        can_cap: {can_cap}
        cap_to_left: {cap_to_left}
        cap_to_right: {cap_to_right}
        square_empty: {square_empty}
        coords: {self.x, self.y}
        """
        #)
        if new_y == self.y + self.y_axis_movement and move_on_same_file and square_empty:  #normal move
            chessboard.force_move_piece(self.x, self.y, new_x, new_y)
        elif self.move_be_two and move_on_same_file and new_y == self.y + self.y_axis_movement * 2 and square_empty:  #first move be 2 squares up
            chessboard.force_move_piece(self.x, self.y, new_x, new_y)
            self.by_enpassant = True
        elif new_y == self.y + self.y_axis_movement and can_cap:  #caputer with a white pawn
            if not square_empty:
                capture(self.x, self.y, new_x, new_y)
            elif cap_to_right and type(chessboard.get_piece(self.x + 1, self.y)) == Pawn:
                if chessboard.get_piece(self.x + 1, self.y).by_enpassant:
                    self.caputer(new_x, new_y)
                else:
                    results = "bad move"
            elif cap_to_left and type(chessboard.get_piece(self.x - 1, self.y)) == Pawn:
                if chessboard.get_piece(self.x - 1, self.y).by_enpassant:
                    self.caputer(new_x, new_y)
                else:
                    results = "bad move"
            else:
                results = "bad move"

        #elif
        else:
            results = "bad move"
            #print("2nd case ran")

        if results == "good move":
            self.x, self.y = new_x, new_y
            self.move_be_two = False
            return None
        self.move_be_two = False
        return "bad move"
    def caputer(self, new_x, new_y):
        if chessboard.get_piece(new_x,new_y) is not None:
            capture(self.x, self.y, new_x,new_y)
        else:
            capped_pawn_y = new_y-self.y_axis_movement
            captured_pieces.append(chessboard.get_piece(new_x, capped_pawn_y))
            chessboard.remove_piece(new_x, capped_pawn_y)
            chessboard.force_move_piece(self.x, self.y, new_x, new_y)


class Knight(Piece): #TODO: finsh knight movement. also a bunch of these pieces will massacere their own. fix it.
    def move(self, new_x, new_y):
        direction = checkers.find_direction(self.x, self.y, new_x, new_y)
        square = chessboard.get_piece(new_x, new_y)
        print(f"direction: {direction}")
        if direction["line"] == "diagon":
            first_move_goes_by = -2 if direction["hort_direct"] == "left" else 2
            second_move_goes_by = -1 if direction["vert_direct"] == "down" else 1
            where_hort_is_first = (self.x + first_move_goes_by, self.y + second_move_goes_by) == (new_x, new_y)

            first_move_goes_by = -2 if direction["vert_direct"] == "down" else 2
            second_move_goes_by = -1 if direction["hort_direct"] == "left" else 1
            where_vert_is_first = (self.x + second_move_goes_by, self.y + first_move_goes_by) == (new_x, new_y)

            print(f"where_hort_is_first: {where_hort_is_first}, where_vert_is_first: {where_vert_is_first}")
            if where_hort_is_first or where_vert_is_first:
                if square is not None and square.side != self.side:
                    capture(self.x,self.y,new_x, new_y)
                    self.x, self.y = new_x, new_y
                    return None
                elif square is not None:
                    return "bad move"
                else:
                    chessboard.force_move_piece(self.x,self.y,new_x, new_y)
                    self.x, self.y = new_x, new_y
                    return None
        return "bad move"

class Rook(Piece):
    def move(self, new_x, new_y):
        #print("I ran")
        #TODO else if for castling
        if self.x == new_x or self.y == new_y:
            blocking_piece = checkers.find_objections(self.x, self.y, new_x, new_y)
            if blocking_piece == (new_x, new_y):
                capture(self.x, self.y, blocking_piece[0], blocking_piece[1])
                self.x, self.y = new_x, new_y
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
        directions = checkers.find_direction(self.x, self.y, new_x, new_y)
        #directions
        if directions["line"] == "diagon":
            vert_goes_by = 1
            hort_goes_by = 1
            if directions["vert_direct"] == "down":
                vert_goes_by = -1
            if directions["hort_direct"] == "left":
                hort_goes_by = -1
            #print(f"{vert_goes_by}, {hort_goes_by}")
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
                elif blocking_piece is None:
                    chessboard.force_move_piece(self.x, self.y, new_x, new_y)
                else:
                    return "bad move"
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

#instead of every path leading to a return of a value, just make it default by putting at end of code
