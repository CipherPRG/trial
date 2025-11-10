#first function is where we will implement to print the board
board = [' '] * 9
def printboard(board):
    print(f"{board[0]}  | {board[1]} |  {board[2]}")
    print("---+---+---")
    print(f"{board[3]}  | {board[4]} |  {board[5]}")
    print("---+---+---")
    print(f"{board[6]}  | {board[7]} |  {board[8]}")

def inputboard(board):
        p = int(input("Enter the position u want to input in between 0-8"))
        if p <= 8 and p >= 0:
            if board[p] == ' ':
                p1 = input("Its player one's turn  ")
                p1.upper()
                if p1 == 'X':
                    board[p] = p1
                else:
                    while p1 != 'X':
                        p1 = input("You have entered the wrong input enter again : ")
                board[p] = p1
        elif p > 8 or board[p] != ' ' or p < 0:
            if p > 8:
                while p > 8 and board[p] != ' ':
                    p = int(input("You have entered the wrong number it isnt between 0 and 8"))
                p1 = input("Its player one's turn  ")
                p1.upper()
                if p1 == 'X':
                    board[p] = p1
                else:
                    while p1 != 'X':
                        p1 = input("You have entered the wrong input enter again : ")
                board[p] = p1
            elif board[p] != ' ':
                while board[p] != ' ':
                    p = int(input("You have entered the wrong number it isnt between 0 and 8"))
                p1 = input("Its player one's turn  ")
                p1.upper()
                if p1 == 'X':
                    board[p] = p1
                else:
                    while p1 != 'X':
                        p1 = input("You have entered the wrong input enter again : ")
                board[p] = p1
            else:
                while p < 0 and board[p] != ' ':
                    p = int(input("You have entered the choice lesser than zero enter again and make sure it isnt in that position which is taken"))
                p1 = input("Its player one's turn  ")
                p1.upper()
                if p1 == 'X':
                    board[p] = p1
                else:
                    while p1 != 'X':
                        p1 = input("You have entered the wrong input enter again : ")
                board[p] = p1
        print("ITS PLAYER'S TWO TURN")
        o = int(input("Enter the position u want to input in between 0-8"))
        if o <= 8 and o >= 0:
            if board[o] == ' ':
                p2 = input("Enter the O")
                p2.upper()
                if p2 == 'O':
                    board[p] = p2
                else:
                    while p2 != 'O':
                        p2 = input("You have entered the wrong input enter again : ")
                        p2.upper()
                board[p] = p2
        elif p > 8 or board[p] != ' ' or p < 0:
            if p > 8 or board[p] != ' ':
                while p > 8 and board[p] != ' ':
                    p = int(input("You have entered the wrong number it isnt between 0 and 8"))
                p2 = input("Its player two's turn : ")
                p2.upper()
                if p2 == 'O':
                    board[p] = p2
                else:
                    while p2 != 'O':
                        p2 = input("You have entered the wrong input enter again : ")
                        p2.upper()
                board[p] = p2
            else:
                while p < 0 or board[p] != ' ':
                    p = int(input("You have entered the choice lesser than zero enter again and make sure it isnt in that position which is taken"))
                p2 = input("Its player two's turn  ")
                p2.upper()
                if p2 == 'O':
                    board[p] = p2
                else:
                    while p2 != 'O':
                        p2 = input("You have entered the wrong input enter again : ")
                        p2.upper()
                board[p] = p2
printboard(board)
inputboard(board)
               
                    





   
