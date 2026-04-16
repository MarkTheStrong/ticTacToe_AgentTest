class ConsoleView:
    
    # Initialize the console view
    def __init__(self):
        
        pass
    
    """----------------------------
    Name: ConsoleView
    Params:
        Board (board) - the game board
    Desc: Console view for the game
    ----------------------------"""
    def display_board(self, board):
        print("\n" + str(board))

    
    """----------------------------
    Name: display_move
    Params:
        mark (str) - the player's mark
        row (int) - the row index
        col (int) - the column index
    Desc: Display a move in the console
    ----------------------------"""
    def display_move(self, mark, row, col):
        print(f"Player {mark} placed at position ({row}, {col})")
    


    """----------------------------
    Name: display_winner
    Params:
        mark (str) - the winners mark
    Desc: Display the winner in the console
    ----------------------------"""
    def display_winner(self, mark):
        print(f"\n***** Player {mark} wins! *****\n")
    
    # Display a draw in the console
    def display_draw(self):
        print("\n***** Game ended in a draw *****\n")