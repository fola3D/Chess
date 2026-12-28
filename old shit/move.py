lazy import parts
lazy import checkers
"""
Two things to look at when checking if a move is legal:
its range, and the pieces blocking it. 
For pawns, you also gotta check if theres a piece to its diagonal left or right

for a rook, we can check if the x is the same or the y is the same
for a bishop, we can check if the location is left, right, up n down, then use meth to see if its in

"""

def remove_piece(x,y):
    checkers.board[x][y] = 0

#note, screw pawns. they arent included below

