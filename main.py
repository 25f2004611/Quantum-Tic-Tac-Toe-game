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
           print("----------")
                        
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

#Switching the players after valid move
def switch_player(current_player):
    if current_player=="X":
        return "O"
    else:
        return "X"


#  Winning Conditions
def check_winner():
    winning_combinations=[
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for a,b,c in winning_combinations:
        if(board[a] is not None and board[a]==board[b]==board[c]):
            return board[a]
    return None


# Main game loop
while True:
    current_player=input("Who will start the game? (X/O): ").upper() #choose the player
    if current_player=="X" or current_player=="O":
        break
    else:
        print("Invalid choice! Please enter either X or O.")

while True:
    display_board()
    try:
         cell=int(input(f"Player {current_player}, choose a cell(0-8): "))
    except ValueError:
        print("please enter a valid number!")
        continue
    if not make_move(cell,current_player):
        continue
    winner=check_winner()
    if winner is not None:
        display_board()
        print(f"Congratulations! Player {winner} wins!")
        break
    if all (cell is not None for cell in board):
        display_board()
        print("Game Draw!")
        break
    current_player=switch_player(current_player)
        

# make_move(cell,current_player)
# switch_player(current_player)
# make_move(2,"O")
# display_board()