lazy import parts, checkers, chessboard

def test_one():
    chessboard.make_piece(5, 0, "White", parts.Bishop)
    chessboard.make_piece(2, 3, "Black")
    acord = checkers.find_objections(5, 0, 2, 3)
    print("blocking piece at:", acord)
def test_two():
    chessboard.make_piece(6,0,"White",parts.Rook)
    chessboard.make_piece(6,5, "Black")
    chessboard.make_piece(6, 4, "Black")
    chessboard.make_piece(6, 3, "Black")
    chessboard.make_piece(6, 2, "Black")
    chessboard.make_piece(6, 1, "Black")

    acord = checkers.find_objections(6, 0, 6, 5)
    print("blocking piece at:", acord)
    while acord is not None:
        chessboard.remove_piece(acord[0], acord[1])
        print("Removed piece at", acord)
        acord = checkers.find_objections(6, 0, 6, 5)
        print("blocking piece at:", acord)
    chessboard.get_piece(6,0).move(6,5)
    print(chessboard.get_piece(6,5))

def test_three():
    chessboard.make_piece(5, 4, "black")
    chessboard.make_piece(6, 4, "white", parts.Rook)
    chessboard.make_piece(7, 4, "black")
    acord = checkers.find_objections(6, 4, 5, 4)
    print("blocking piece at:", acord)
    chessboard.remove_piece(acord[0], acord[1])
    acord = checkers.find_objections(6, 4, 7, 4)
    print("blocking piece at:", acord)
    chessboard.remove_piece(acord[0], acord[1])

def test_four(): #TODO check his out before making gui
    chessboard.make_piece(6, 4, "white", parts.Rook)
    print(chessboard.get_piece(6, 4))
    print(chessboard.get_piece(6,4).move(6,5))
    print(chessboard.get_piece(6, 5))

test_two()