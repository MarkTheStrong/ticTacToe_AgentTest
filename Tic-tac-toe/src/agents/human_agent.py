class HumanAgent:
    """-------------------------------
        Name: HumanAgent
        Params:
            mark (str) - The player's mark ('X' or 'O')
        Desc: A human player that prompts for input to make a move.
    ----------------------------------"""
    def __init__(self, mark):
        self.mark = mark
    
    """--------------------------------
        Name: get_move
        Params:
            board (Board) - The game board
        Returns:
            tuple - (row, col) representing the player's move
        Desc: Get a move from the human player by prompting for input and validating it.
    --------------------------------"""
    def get_move(self, board):
        valid_moves = board.get_valid_moves()
        # gets val movesa
        
        while True:
            try:
                row = int(input(f"Player {self.mark}, enter row (0-{board.size-1}): "))
                col = int(input(f"Player {self.mark}, enter col (0-{board.size-1}): "))
                
                if (row, col) in valid_moves:
                    return (row, col)
                #checks if move is valid and returns it if it is 
                
                else:
                    print(f"Invalid move! Choose from available moves: {valid_moves}")
            except ValueError:
                print("Please enter valid numbers.")