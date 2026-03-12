board = [" "] * 9
player = "X"

while True:
    print(board[0], "|", board[1], "|", board[2])
    print(board[3], "|", board[4], "|", board[5])
    print(board[6], "|", board[7], "|", board[8])
    print()

    move = int(input("Zaidejas " + player + " pasirink langeli (1-9): ")) - 1

    if board[move] == " ":
        board[move] = player
    else:
        print("Langelis uzimtas")
        continue

    if (board[0] == board[1] == board[2] != " " or
            board[3] == board[4] == board[5] != " " or
            board[6] == board[7] == board[8] != " " or
            board[0] == board[3] == board[6] != " " or
            board[1] == board[4] == board[7] != " " or
            board[2] == board[5] == board[8] != " " or
            board[0] == board[4] == board[8] != " " or
            board[2] == board[4] == board[6] != " "):
        print(board[0], "|", board[1], "|", board[2])
        print(board[3], "|", board[4], "|", board[5])
        print(board[6], "|", board[7], "|", board[8])
        print()
        print("Laimėjo", player)
        break

    if " " not in board:
        print("Lygiosios")
        break

    if player == "X":
        player = "O"
    else:
        player = "X"