import random
import time
import copy

class AlphaBetaAgent:
    """----------------------------
    Name: AlphaBetaAgent
    Params:
        mark (str) - The player's mark ('X' or 'O')
        max_depth (int) - Maximum search depth for the minimax algorithm
    Desc: An AI agent that uses the Alpha-Beta Pruning algorithm 
          for best move
    -------------------------------"""
    def __init__(self, mark, max_depth=9):
        
        self.mark = mark
        self.opponent_mark = 'O' if mark == 'X' else 'X'
        self.max_depth = max_depth
        self.nodes_evaluated = 0
        self.pruned_branches = 0
        self.last_tree = None 
        # this is for visuals
    

    """----------------------------
    Name: get_move
    Params:
        board (Board) - The game board
    Returns:
        tuple: (row, col) representing the best move
    Desc: Get the best move using the Alpha-Beta Pruning algorithm
    -------------------------------"""
    def get_move(self, board):
        
        self.nodes_evaluated = 0
        self.pruned_branches = 0
        start_time = time.time()
        
        
        valid_moves = board.get_valid_moves()
        
        
        if len(valid_moves) == 1:
            return valid_moves[0]
        # if one move avail then just uses it
        
        
        if hasattr(board, 'size') and board.size <= 3:  # Only track tree for small boards
            self.last_tree = {"root": {"state": copy.deepcopy(board.get_state()), "children": {}}}
            current_tree = self.last_tree["root"]
        else:
            self.last_tree = None
            current_tree = None
        # Initialize variables for tree visualization
        
        best_score = float('-inf')
        best_moves = []
        alpha = float('-inf')
        beta = float('inf')
        
        # goes through val moves
        for move in valid_moves:

            # creates copy of board
            board_copy = copy.deepcopy(board)
            row, col = move
            
            # works on copy
            board_copy.make_move(row, col, self.mark)
            
            # Calculate score using alpha-beta pruning
            score = self.alpha_beta(board_copy, self.max_depth, alpha, beta, False, current_tree, move)
            
            
            if score > best_score:
                best_score = score
                best_moves = [move]
            elif score == best_score:
                best_moves.append(move)
                #updates best scores
            
            
            alpha = max(alpha, best_score)
            #updates alpha
        
        
        end_time = time.time()
        from utils.metrics import MetricsCollector
        MetricsCollector().record_algorithm_stats('alphabeta', self.nodes_evaluated, end_time - start_time)
        MetricsCollector().record_pruned_branches('alphabeta', self.pruned_branches)
        # Record algorithm statistics
        
        
        return random.choice(best_moves)
        # returns random move from the option of best moves
    


    """----------------------------
    Name: alpha_beta
    Params:
        board (Board) - The game board
        depth (int) - Current search depth
        alpha (float) - Alpha value
        beta (float) - Beta value
        is_maximizing (bool) - True if maximizing player, False otherwise
        tree_node (dict) - Node in the visualization tree (optional)
        last_move (tuple) - The move that led to this state (optional)
    Returns:
        int: The score for the current state
    Desc: The Alpha-Beta Pruning algorithm implementation
    -------------------------------"""
    def alpha_beta(self, board, depth, alpha, beta, is_maximizing, tree_node=None, last_move=None):
       
        self.nodes_evaluated += 1
        
        if tree_node is not None and last_move is not None:
            move_key = f"{last_move[0]},{last_move[1]}"
            tree_node["children"][move_key] = {
                "state": copy.deepcopy(board.get_state()),
                "children": {},
                "score": None,
                #score fills in later
                "pruned": False
            }

            
            current_node = tree_node["children"][move_key]
            #adds the current state to the tree if tracking


        else:
            current_node = None
        
        
        winner = board.get_winner()
        #checks if there is a winner

        if winner == self.mark:
            if current_node:
                current_node["score"] = 10 + depth 
            #prefers winning soon 
            return 10 + depth
        elif winner == self.opponent_mark:
            if current_node:
                current_node["score"] = -10 - depth
            #prefers losing later
            return -10 - depth
        elif board.is_full() or depth == 0:
            if current_node:
                current_node["score"] = 0
            return 0
        
        
        valid_moves = board.get_valid_moves()
        #gets valid moves
        
        if is_maximizing:
            max_score = float('-inf')
            for move in valid_moves:
                board_copy = copy.deepcopy(board)
                row, col = move
                board_copy.make_move(row, col, self.mark)
                score = self.alpha_beta(board_copy, depth - 1, alpha, beta, False, current_node, move)
                max_score = max(max_score, score)
                
                
                alpha = max(alpha, max_score)
                #updates alpha
                
                #------------------
                # Alpha-beta pruning
                #------------------
                if beta <= alpha:
                    self.pruned_branches += 1
                    if current_node:
                        move_key = f"{move[0]},{move[1]}"
                        if move_key in current_node["children"]:
                            current_node["children"][move_key]["pruned"] = True
                    break
            
            if current_node:
                current_node["score"] = max_score
            return max_score
        
        else:
            min_score = float('inf')
            for move in valid_moves:
                board_copy = copy.deepcopy(board)
                # creates copy of board


                row, col = move
                board_copy.make_move(row, col, self.opponent_mark)
                score = self.alpha_beta(board_copy, depth - 1, alpha, beta, True, current_node, move)
                min_score = min(min_score, score)
                
                
                beta = min(beta, min_score)
                #updates beta
                
                # Alpha-beta pruning
                if beta <= alpha:
                    self.pruned_branches += 1
                    if current_node:
                        move_key = f"{move[0]},{move[1]}"
                        if move_key in current_node["children"]:
                            current_node["children"][move_key]["pruned"] = True
                    break
                #if beta is less than alpha then prune
            
            if current_node:
                current_node["score"] = min_score
            return min_score