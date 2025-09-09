import random

##making a new empty board

def game_board():
    return [" "] * 9


##printing board in simple way

def print_board(board):
    print("\n")
    print(board[0] 
          if board[0] != " " 
          else 1, "|", board[1] if board[1] != " " 
          else 2, "|", board[2] if board[2] != " " 
          else 3)
    
    print("--+---+--")
    print(board[3] 
          if board[3] != " "
         else 4, "|", board[4] 
         if board[4] != " " 
         else 5, "|", board[5] 
         if board[5] != " " 
         else 6)
    
    print("--+---+--")
    print(board[6] 
         if board[6] != " " 
          else 7, "|", board[7] 
          if board[7] != " " 
          else 8, "|", board[8] 
          if board[8] != " " 
          else 9)
    print("\n")





                                                                                             #winner checking
def check_winner(board):
    win_patterns = [
        (0,1,2), (3,4,5), (6,7,8),   # rows
        (0,3,6), (1,4,7), (2,5,8),   # column
        (0,4,8), (2,4,6)             # diagonals
    ]
    for a,b,c in win_patterns:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None





                                                                                                 ##human move
def player_turn(board, symbol):                                                    
    while True:
        try:
            move = int(input(f"Your turn ({symbol}), pick 1-9: "))
            if move < 1 or move > 9:
                print("Check Your Range Again.")
                continue
            if board[move-1] != " ":
                print("Wrong Spot!")
                continue
            board[move-1] = symbol
            break
        except ValueError:
            print("Only Numbers Allowed,Please eNTER a valid number!")




                                                                                                  # computer move
def computer_turn(board, symbol):
    print("I'm thinking...")
    free = [i for i in range(9) if board[i] == " "]
    choice = random.choice(free)
    board[choice] = symbol




                                                                                  #human vs human

def play_two_players():
    board = game_board()
    turn = "X"
    while True:
        print_board(board)
        player_turn(board, turn)
        win = check_winner(board)
        if win:
            print_board(board)
            print(win, "Wins!")
            break
        if " " not in board:
            print_board(board)
            print("Draw!")
            break
        turn = "O" if turn == "X" else "X"




                                                                                    #human vs computer

def play_vs_computer():
    board = game_board()
    human = input("Choose Between X or O? ")

    if human not in ["X","O"]:
        human = "X"

    comp = "O" if human == "X" else "X"
    turn = "X"  #X always starts


    while True:
        print_board(board)
        if turn == human:
            player_turn(board, human)
        else:
            computer_turn(board, comp)
        win = check_winner(board)
        if win:
            print_board(board)
            if win == human:
                print("You win!")
            else:
                print("System wins")
            break


        if " " not in board:
            print_board(board)
            print("Draw!")
            break


        turn = "O" if turn == "X" else "X"



                                                                                        # main menu
def interface():
    while True:
        print("\n=== Tic Tac Toe ===")
        print("1. Human vs Human")
        print("2. Human vs Computer")
        print("3. Quit")
        choice = input("Choose: ")

        if choice == "1":
            play_two_players()

        elif choice == "2":
            play_vs_computer()

        elif choice == "3":
            print("Bye see You Soon!")
            break


        else:
            print("Invalid choice, Choose Between 1 2 3.")

if __name__ == "__main__":
 interface()
