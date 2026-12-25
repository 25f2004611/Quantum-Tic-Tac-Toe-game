def check_winner(board):
    winner_combinations=[
        (0,1,2),
        (3,4,5),
        (6,7,8),
        (0,3,6),
        (1,4,7),
        (2,5,8),
        (0,4,8),
        (2,4,6)
    ]

    for a,b,c in winner_combinations:
        if board[a]==board[b]==board[c] and board[a] is not None:
            return board[a]
    return None


def check_draw(board):
    return all(cell is not None for cell in board)
