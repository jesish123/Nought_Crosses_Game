import random
import os.path
import json
random.seed()

def draw_board(board):
    # develop code to draw the board
    print(" ----------- ")
    for row in board:
        print(f"| {' | '.join(row)} |")
        print(" ----------- ")
    pass

def welcome(board):
    # prints the welcome message
    print("Welcome to the Unbeatable Noughts and Crosses game.")
    # display the board by calling draw_board(board)
    draw_board(board)
          
    pass

def initialise_board(board):
    # develop code to set all elements of the board to one space ' '
    board = [[' ' for r in range(3)]for c in range(3)]
    return board
    
def get_player_move(board):
    # develop code to ask the user for the cell to put the X in,
    # and return row and col
    while True:
        try:
            choice = int(input('''
                    
                    1 2 3
                    4 5 6
Choose your number: 7 8 9 : '''))
            if 1 <= choice <= 9:
                row = (choice - 1) // 3
                col = (choice - 1) % 3
                if board[row][col] ==' ':
                    return row, col
                else:
                    print("That square is already taken.")
            else:
                    print("invalid move")
        except ValueError:
            print("Please enter valid numbers.")

    
def choose_computer_move(board):
    # develop code to let the computer chose a cell to put a nought in
    # and return row and col
    move = [(r,c) for r in range(3) for c in range(3)if board[r][c] == ' ']
    row, col = random.choice(move)
    return row, col


def check_for_win(board, mark):
    # develop code to check if either the player or the computer has won
    # return True if someone won, False otherwise
    for i in range(3):
        if all([cell == mark for cell in board[i]]) or all([board[j][i] == mark for j in range(3)]):
            return True
    if all([board[i][i] == mark for i in range(3)]) or all([board[i][2-i] == mark for i in range(3)]):
        return True
    return False

def check_for_draw(board):
    # develop cope to check if all cells are occupied
    # return True if it is, False otherwise
    for row in board:
        for cell in row:
            if cell == ' ':
                return False
    return True
        
def play_game(board):
    # develop code to play the game
    # star with a call to the initialise_board(board) function to set
    # the board cells to all single spaces ' '
    # then draw the board
    # then in a loop, get the player move, update and draw the board
    # check if the player has won by calling check_for_win(board, mark),
    # if so, return 1 for the score
    # if not check for a draw by calling check_for_draw(board)
    # if drawn, return 0 for the score
    # if not, then call choose_computer_move(board)
    # to choose a move for the computer
    # update and draw the board
    # check if the computer has won by calling check_for_win(board, mark),
    # if so, return -1 for the score
    # if not check for a draw by calling check_for_draw(board)
    # if drawn, return 0 for the score
    #repeat the loop
    board = initialise_board(board)
    draw_board(board)
    while True:
        row, col = get_player_move(board)
        board[row][col] = 'X'
        draw_board(board)
        if check_for_win(board, 'X'):
            print("You win!")
            return 1
        if check_for_draw(board):
            print("It's a draw!")
            return 0

        row, col = choose_computer_move(board)
        print(f"Computer chooses: {row}, {col}")
        board[row][col] = 'O'
        draw_board(board)
        if check_for_win(board, 'O'):
            print("Computer wins!")
            return -1
        if check_for_draw(board):
            print("It's a draw!")
    return 0
                    
                
def menu():
    # get user input of either '1', '2', '3' or 'q'
    # 1 - Play the game
    # 2 - Save score in file 'leaderboard.txt'
    # 3 - Load and display the scores from the 'leaderboard.txt'
    # q - End the program
    print("Enter one of the options:")
    print("1 - Play the game")
    print("2 - Save score in file 'leaderboard.txt'")
    print("3 - Load and display the scores from the 'leaderboard.txt'")
    print("q - End the program")
    choice = input("Enter your choice: ")
    return choice

def load_scores():
    # develop code to load the leaderboard scores
    # from the file 'leaderboard.txt'
    # return the scores in a Python dictionary
    # with the player names as key and the scores as values
    # return the dictionary in leaders
    leaders = {}
    try:
        if os.path.exists("leaderboard.txt"):
            with open("leaderboard.txt", "r") as Coursework2:
                content = Coursework2.read().strip()
                if content:
                    leaders = json.loads(content)
    except (json.JSONDecodeError, ValueError):
        print("leaderboard.txt is invalid. Starting with a new leaderboard.")
    return leaders 

    
def save_score(score):
    # develop code to ask the player for their name
    # and then save the current score to the file 'leaderboard.txt'
    name = input("Enter your name: ")
    leaders = load_scores()
    leaders[name] = leaders.get(name, 0) + score
    with open("leaderboard.txt", "w") as Coursework2:
        json.dump(leaders,Coursework2)
    return


def display_leaderboard(leaders):
    # develop code to display the leaderboard scores
    # passed in the Python dictionary parameter leader
    print("\nLeaderboard:")
    for name, score in sorted(leaders.items(), key=lambda x: x[1], reverse=True):
        print(f"{name}: {score}")
    pass

