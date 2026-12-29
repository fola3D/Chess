lazy import checkers
lazy import chessboard
lazy import parts


# TODO: all the for loops are very similar, make a function?
def test_one():
    chessboard.make_piece(5, 0, "White", parts.Bishop)
    chessboard.make_piece(2, 3, "Black")
    acord = checkers.find_objections(5, 0, 2, 3)
    print("blocking piece at:", acord)


def test_two():
    chessboard.make_piece(6, 0, "White", parts.Rook)
    chessboard.make_piece(6, 5, "Black")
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
    chessboard.get_piece(6, 0).move(6, 5)
    print(chessboard.get_piece(6, 5))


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


def test_four():  # TODO check his out before making gui
    chessboard.make_piece(6, 4, "white", parts.Rook)
    print(chessboard.get_piece(6, 4))
    print(chessboard.get_piece(6, 4).move(6, 5))
    print(chessboard.get_piece(6, 5))


def test_five():  # rook takes pawn
    rook_x = 5
    rook_y = 0
    pawn_x = 5
    pawn_y = 6
    chessboard.make_piece(rook_x, rook_y, "White", parts.Rook)
    chessboard.make_piece(pawn_x, pawn_y, "Black")
    print(chessboard.get_piece(rook_x, rook_y).move(pawn_x, pawn_y))
    #
    print(chessboard.get_piece(rook_x, rook_y))
    print(chessboard.get_piece(pawn_x, pawn_y))


def test_six():  # bishop takes pawn
    bishop_x = 5
    bishop_y = 5
    pawn_x = 6
    pawn_y = 6
    chessboard.make_piece(bishop_x, bishop_y, "White", parts.Bishop)
    chessboard.make_piece(pawn_x, pawn_y, "Black")
    print(chessboard.get_piece(bishop_x, bishop_y).move(pawn_x, pawn_y))
    #
    print(chessboard.get_piece(bishop_x, bishop_y))
    print(chessboard.get_piece(pawn_x, pawn_y))


def test_sev():  # queen takes twice
    queen_x = 5
    queen_y = 0
    pawn_one_x = 6
    pawn_one_y = 5
    pawn_two_x = 6
    pawn_two_y = 6
    chessboard.make_piece(queen_x, queen_y, "White", parts.Queen)
    chessboard.make_piece(pawn_one_x, pawn_one_y, "Black")
    #chessboard.make_piece(pawn_two_x, pawn_two_y, "Black")

    print(chessboard.get_piece(queen_x, queen_y).move(pawn_one_x, pawn_one_y))
    #print(chessboard.get_piece(pawn_one_x, pawn_one_y).move(pawn_two_x, pawn_two_y))
    #
    print(chessboard.get_piece(queen_x, queen_y))
    print(chessboard.get_piece(pawn_one_x, pawn_one_y))
    #print(chessboard.get_piece(pawn_two_x, pawn_two_y))
    print(chessboard.board)

test_sev()