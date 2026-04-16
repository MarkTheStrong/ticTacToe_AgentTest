import numpy as np

class Board:
    def __init__(self, size=3):
        """------------------------------
        Name: Board
        Params:
            size - Size of the board (3 for 3x3, 5 for 5x5)
        Desc: Main game class that manages the game state,
              player turns, and interactions between agents and the board.
        ----------------------------------"""
        self.size = size
        self.board = np.full((size, size), ' ')
        self.win_length = 3 if size == 3 else 5  
            # win condition length (3-in-a-row for 3x3, 5-in-a-row for 5x5)
        
        
        self.move_history = []
            # tracks move history for visualization purposes
        self.move_count = 0 
            #move count

    
        """------------------------------
        Name: make_move
        Params:
            row - Row index (int)
            col - Column index (int)
            mark - Player's mark ('X' or 'O') (str)
        Returns:
            bool - True if the move was valid, False otherwise
        Desc: function that makes a move and updates the board state.
              Validates the move and updates the board, move history, and move count.
        ---------------------------------"""
    def make_move(self, row, col, mark):

        if not self.is_valid_move(row, col):
            return False
        
        self.board[row, col] = mark
        # update board state
        self.move_history.append((row, col, mark))
        # update move history
        self.move_count += 1  
        # increment move count
        return True

    """------------------------------
       Name: is_valid_move
       Params:
           row - Row index (int)
           col - Column index (int)
       Returns:
           bool - True if the move is valid, False otherwise
       Desc: checks if a move is valid (within bounds and on an empty cell).
       -------------------------------"""
    def is_valid_move(self, row, col): 
        return 0 <= row < self.size and 0 <= col < self.size and self.board[row, col] == ' '

    """------------------------------
        Name: get_valid_moves
        Returns:
            list- List of (row, col) tuples representing valid moves
        Desc: gets the valid movies for the board
    ---------------------------------"""
    def get_valid_moves(self):
        return [(row, col) for row in range(self.size) for col in range(self.size) if self.is_valid_move(row, col)]


    """------------------------------
        Name: is_full
        Returns:
            bool - True if the board is full
        Desc: checks if the board is full
    ---------------------------------"""
    def is_full(self):
        return len(self.get_valid_moves()) == 0

    """------------------------------
       Name: check_win
       Params: 
            mark - Player's mark ('X' or 'O') (str)
       Returns: 
            bool - True if the player has won, False otherwise
       Desc: checks if a player has won by checking rows, 
             columns, and diagonals for the required number of marks in a row.
    ---------------------------------"""
    def check_win(self, mark):
        
        
        #------------------------------
        # Checking rows ----------------------------------------
        #------------------------------
        for row in range(self.size):
            for col in range(self.size - self.win_length + 1):
                if all(self.board[row, col+i] == mark for i in range(self.win_length)):
                    return True
        #------------------------------
        # Checking columns ----------------------------------------
        #------------------------------
        for col in range(self.size):
            for row in range(self.size - self.win_length + 1):
                if all(self.board[row+i, col] == mark for i in range(self.win_length)):
                    return True
        #------------------------------
        # Checking diagonals (down ->right) ----------------------------------------
        #------------------------------
        
        for row in range(self.size - self.win_length + 1):
            for col in range(self.size - self.win_length + 1):
                if all(self.board[row+i, col+i] == mark for i in range(self.win_length)):
                    return True

        #------------------------------
        # Checking diagonals (up -> right) ----------------------------------------
        #------------------------------
        for row in range(self.win_length - 1, self.size):
            for col in range(self.size - self.win_length + 1):
                if all(self.board[row-i, col+i] == mark for i in range(self.win_length)):
                    return True

        return False
    

    
    # gets the winner of game for the user, none means draw
    def get_winner(self):
        if self.check_win('X'):
            return 'X'
        elif self.check_win('O'):
            return 'O'
        else:
            return None


    # checks if the game is over returns true or false checks if winner or full
    def is_game_over(self):
        return self.get_winner() is not None or self.is_full()

    # returns the current state of the board
    def get_state(self):
        return self.board.copy()
    
    # returns the current player based on move count
    def get_current_player(self):
        return 'X' if self.move_count % 2 == 0 else 'O'

    # returns a string rep of board for console
    def __str__(self):
        s = ""
        for row in range(self.size):
            s += "|"
            for col in range(self.size):
                s += f" {self.board[row, col]} |"
            s += "\n"
            if row < self.size - 1:
                s += "-" * (self.size * 4 + 1) + "\n"
        return s
