board=[None]*9

#display the board
def display_board():
   
    for i in range(0,9,3):
        rows=[]
        for j in range(i,i+3):
            if board[j] is None:
                rows.append(str(j))
            else:
                rows.append(board[j])
        print(" | ".join(rows))
        if i<6:
           print("------------")
                        
# make move 
def make_move(cell,player):
    if cell <0 or cell > 8:
        print("Invalid move")
        return False
    if board[cell] is not None:
        print("cell is already occupied")
        return False
    board[cell]=player
    return True


make_move(4,"X")
make_move(2,"O")
display_board()