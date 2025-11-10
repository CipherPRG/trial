# ---- Tic Tac Toe ----

# Initialize board
board = [' '] * 9

def printboard(board):
    print(f"{board[0]}  | {board[1]} |  {board[2]}")
    print("---+---+---")
    print(f"{board[3]}  | {board[4]} |  {board[5]}")
    print("---+---+---")
    print(f"{board[6]}  | {board[7]} |  {board[8]}")


def inputboardx(board):
    p = int(input("Enter the position (0-8) for X: "))

    while p < 0 or p > 8:
        p = int(input("Enter a number between 0-8: "))
    
    while board[p] != ' ':
        p = int(input("That spot is taken, choose another: "))
    
    # Place X
    board[p] = 'X'
    printboard(board)

    if check_win(board):
        return


def inputboardo(board):
    o = int(input("Enter the position (0-8) for O: "))
    
    # Validate position
    while o < 0 or o > 8:
        o = int(input("Enter a number between 0-8: "))
    
    # Check if spot is taken
    while board[o] != ' ':
        o = int(input("That spot is taken, choose another: "))
    
    # Place O
    board[o] = 'O'
    printboard(board)

    if check_win(board):
        return


def check_win(board):
    # ---- Check rows ----
    for row in range(0, 9, 3):  
        if board[row] == board[row+1] == board[row+2] != ' ':
            print(f"{board[row]} wins!")
            return True

    for col in range(3):  
        if board[col] == board[col+3] == board[col+6] != ' ':
            print(f"{board[col]} wins!")
            return True

    diggy = [(0, 4, 8), (2, 4, 6)]
    for d in diggy:
        if board[d[0]] == board[d[1]] == board[d[2]] != ' ':
            print(f"{board[d[0]]} wins!")
            return True

    if ' ' not in board:
            print("It's a draw!")
            return True
    
    return False

# ---- Game Loop ----
print("WELCOME TO TIC-TAC-TOE")
printboard(board)
while not check_win(board):
    inputboardx(board)
    if check_win(board):
        break
    inputboardo(board)
print("THANK YOU")
