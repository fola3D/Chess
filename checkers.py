import chessboard

def check_move(new_pos, old_pos, piece):  # player1, player2
    pass
def check_promotion():
    pass
def check_check():
    pass
def check_mate():
    pass


def cal_move_range(x,y):
    vert_cord = []
    hort_cord = []
    diagon_cord = []
    for z in range(0,8):
        vert_cord.append((x,z))
    for i in range(0,8):
        hort_cord.append((i,y))
    for i,z in zip(range(x,8),range(y,8)):
        diagon_cord.append((i,z))
    return {"vert":vert_cord, "hort":hort_cord, "diagon":diagon_cord}


def check_for_valid_move_range():
    pass


def find_objections(old_x, old_y, new_x, new_y):
    move = find_direction(old_x, old_y, new_x, new_y)
    #print("move_diec:", move_direction)
    results = 1
    match move["line"]:
        case "hort":
            results = check_blocks_hort(old_x, new_x, old_y, move["direction"])
        case "vert":
            results = check_blocks_vert(old_y, new_y, old_x, move["direction"])
        case "diagon":
            #print("matched with diagon")
            results = check_blocks_diagon(old_x, old_y, new_x, new_y, move["vert_direct"], move["hort_direct"])
    return results


def find_direction(old_x, old_y, new_x, new_y):
    # seeing if a move was vert, hort, or diagonal
    if old_x == new_x:
        #then its vert
        if old_y < new_y: #then we are going up
            return {"line":"vert","direction":"up"}
        else: #down
            return {"line":"vert","direction":"down"}
    elif old_y == new_y:
        #then its hort
        if old_x < new_x: #then we are going right
            return {"line":"hort","direction":"right"}
        else: #left
            return {"line":"hort","direction":"left"}
    else:
        #HAS to be diagonal
        if old_x < new_x: #going right
            hort_move = "right"
        else: #going left
            hort_move = "left"
        if old_y < new_y:  # then we are going up
            vert_move = "up"
        else:  # down
            vert_move = "down"
        return {"line":"diagon","hort_direct":hort_move, "vert_direct":vert_move}


def check_blocks_hort(old_x, new_x, y, direction):
    go_by = 1
    if direction == "left":
        go_by = -1
    for x in range(old_x + go_by, new_x + go_by, go_by):
        if chessboard.get_piece(x, y) is not None:
            return x, y
    return None


def check_blocks_vert(old_y, new_y, x, direction):
    go_by = 1
    #print("am running")
    if direction == "down":
        go_by = -1
    #print(go_by)
    #print(old_y, new_y, x, direction)
    for y in range(old_y + go_by, new_y + go_by, go_by):
        #print(x,y)
        if chessboard.get_piece(x, y) is not None:
            return x, y
    return None


def check_blocks_diagon(old_x, old_y, new_x, new_y, vert, hort):
    #print(old_x, old_y, new_x, new_y)
    #print(vert)
    #print(hort)
    vert_goes_by = 1
    hort_goes_by = 1
    if vert == "down":
        vert_goes_by = -1
    if hort == "left":
        hort_goes_by = -1
    #print(f"{vert_goes_by}, {hort_goes_by}")
    for x, y in zip(range(old_x + hort_goes_by, new_x + hort_goes_by, hort_goes_by), range(old_y + vert_goes_by, new_y + vert_goes_by, vert_goes_by)):
        #print(f"({x},{y})")
        if chessboard.get_piece(x, y) is not None:
            return x,y
    return None
