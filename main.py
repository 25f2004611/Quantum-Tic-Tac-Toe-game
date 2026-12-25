from board import create_board, display_board
from quantum_move import quantum_move
from quantum_graph import create_graph, add_quantum_move, detect_cycles
from measurement import measure_move
from game_logic import check_winner, check_draw

board = create_board()
G = create_graph()

players = ["X", "O"]
turn = 0

print("QUANTUM TIC-TAC-TOE")

while True:

    player = players[turn % 2]

    print("\nCurrent board:")
    display_board(board)

    print(f"\nPlayer {player}'s turn")

    try:
        a = int(input("Select first cell (0-8): "))
        b = int(input("Select second cell (0-8): "))

        if not (0 <= a <= 8 and 0 <= b <= 8):
            print("Choose cells between 0 and 8.")
            continue

        if a == b or board[a] is not None or board[b] is not None:
            print("Choose two different empty cells.")
            continue

        qc = quantum_move(a, b)

        # Measure the move ancilla
        outcome = measure_move(qc)

        selected_cell = a if outcome == 0 else b

        board[selected_cell] = player

        add_quantum_move(G, a, b)

        cycles = detect_cycles(G)
        print("Detected cycles:", cycles)

        winner = check_winner(board)

        if winner:
            display_board(board)
            print(f"Player {winner} wins!")
            break

        if check_draw(board):
            display_board(board)
            print("Game is a draw!")
            break

        turn += 1

    except ValueError as error:
        print("Invalid input:", error)

print("\nGame over!")