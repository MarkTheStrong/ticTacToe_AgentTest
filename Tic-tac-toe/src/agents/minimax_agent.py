import random
import time
import copy

class MinimaxAgent:
    """--------------------------------
    Name: MinimaxAgent
    Params:
        mark (str) - The player's mark ('X' or 'O')
        max_depth (int) - Maximum search depth for the minimax algorithm
    Desc: An AI agent that uses the Minimax algorithm 
          with alpha-beta pruning for best move
    --------------------------------"""
    def __init__(self, mark, max_depth=9):
        
        self.mark = mark
        self.opponent_mark = 'O' if mark == 'X' else 'X'
        self.max_depth = max_depth
        self.nodes_evaluated = 0

        self.last_tree = None 
        # this is for visuals
    
    """--------------------------------
    Name: get_move
    Params:
        board (Board) - The game board
    Returns:
        tuple - (row, col) representing the best move
    Desc: Get the best move using the Minimax algorithm
    --------------------------------"""
    def get_move(self, board):
        
        self.nodes_evaluated = 0
        start_time = time.time()
        
        valid_moves = board.get_valid_moves()
        
        
        if len(valid_moves) == 1:
            return valid_moves[0]
        #if only one option use it
        
        
        
        best_score = float('-inf')
        best_moves = []
        
        #iterating over every valid move
        for move in valid_moves:
            board_copy = copy.deepcopy(board)
            #copying board to not mess orig
            row, col = move
            
            
            board_copy.make_move(row, col, self.mark)
            # working on copy

            
            score = self.minimax(board_copy, self.max_depth, False, float('-inf'),float('inf'))
            #calc score using minimax
            
           
            if score > best_score:
                best_score = score
                best_moves = [move]
            elif score == best_score:
                best_moves.append(move)
            # updating best score and moves
        

        end_time = time.time()
        from utils.metrics import MetricsCollector
        MetricsCollector().record_algorithm_stats('minimax', self.nodes_evaluated, end_time - start_time)
        # recording metrics

        # returns random move from best moves to add some variability
        return random.choice(best_moves)
    


    """--------------------------------
    Name: minimax
    Params:
        board (Board) - The game board
        depth (int) - Current search depth
        is_maximizing (bool) - True if maximizing player, False otherwise
        tree_node (Node) - Node in the visualization tree (optional)
        last_move (tuple) - The move that led to this state (optional)
    Returns:
        int - The score for the current state
    Desc: The Minimax algorithm implementation

    --------------------------------"""
    def minimax(self, board, depth, is_maximizing, alpha,beta):

        self.nodes_evaluated +=1
        winner = board.get_winner()
        if winner == self.mark:
          
            return 10 + depth
        elif winner == self.opponent_mark:
           
            return -10 - depth
        elif board.is_full() or depth == 0:
           
            return 0
        
        valid_moves = board.get_valid_moves()
        
        # ------------------------------
        # Maximizing player ----------------------------------------
        # ------------------------------
        if is_maximizing:
            max_score = float('-inf')
            for move in valid_moves:
                board_copy = copy.deepcopy(board)
                row, col = move
                board_copy.make_move(row, col, self.mark)
                score = self.minimax(board_copy, depth - 1, False, alpha, beta)
                max_score = max(max_score, score)
                alpha = max(alpha, score)
                if beta <= alpha:
                    break
            return max_score
        # this is for maximizing player,
        # iterates over valid moves and calc score using minimax,
        # updating max score and alpha, and breaking if beta <= alpha
        

        # ------------------------------
        # Minimizing player ----------------------------------------
        # ------------------------------
        else:
            min_score = float('inf')
            for move in valid_moves:
                board_copy = copy.deepcopy(board)
                row, col = move
                board_copy.make_move(row, col, self.opponent_mark)

                score = self.minimax(board_copy, depth - 1, True, alpha, beta)
                min_score = min(min_score, score)
                beta= min(beta, score)
                if beta <= alpha:
                    break
            return min_score
        # this is for minimizing player,
        # iterates over valid moves and calc score using minimax,
        # updating min score and beta, and breaking if beta <= alpha
