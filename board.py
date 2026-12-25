#initialize the classical board
def create_board():
    return [None]*9


#display the board
def display_board(board):
   
    for i in range(0,9,3):
        rows=[]
        for j in range(i,i+3):
            if board[j] is None:
                rows.append(str(j))
            else:
                rows.append(board[j])
        print(" | ".join(rows))
        if i<6:
           print("----------")

def update_board(board,results,player):
    for cell,value in results.items():
        if value==1:
            board[cell]=player
    return board
