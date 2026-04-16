import time
from game.board import Board

class TicTacToe:
    def __init__(self, board_size=3, agent1=None, agent2=None, view=None, metrics=None, tree_viz=None, quiet=False):
        """------------------------------
        Name: TicTacToe
        Params: 
            board_size - Size of the board (3 for 3x3, 5 for 5x5)
            agent1 - First player (X)
            agent2 - Second player (O)
            view - Visualization component
            metrics - Metrics collector
            tree_viz - Tree visualizer (optional)
            quiet - If True, minimal output will be shown
        Desc: Main game class that manages the game state,
              player turns, and interactions between agents and the board.
        ----------------------------------"""
        self.board = Board(board_size)

        self.agent1 = agent1  
        self.agent2 = agent2 
        # either X or O can be human or AI agents

        self.view = view
        self.metrics = metrics
        self.tree_viz = tree_viz
        self.quiet = quiet
        
        # tracks current player def= X 
        self.current_player = 'X'
    
    """-----------------------------------
       Name: switch_player
       Desc: Switches the current player from 'X' to 'O' or vice versa
    --------------------------------------"""
    def switch_player(self):
        
        self.current_player = 'O' if self.current_player == 'X' else 'X'
    
    """-----------------------------------
       Name: get_current_agent
       Returns: 
            agent(agent) - The agent corresponding to the current player
       Desc: Returns the agent corresponding to the current player.
             If the current player is human, returns None.
    --------------------------------------"""
    def get_current_agent(self):
        
        return self.agent1 if self.current_player == 'X' else self.agent2

    """-----------------------------------
       Name: play
       Returns: 
            String/None - winners symbol or none if draw
       Desc: Plays the game until completion.
             Returns the mark of the winner ('X' or 'O'), or None for a draw.
    --------------------------------------"""
    def play(self):
        
        if not self.quiet:
            self.view.display_board(self.board)
        
        while not self.board.is_game_over():
            
            current_agent = self.get_current_agent()
            #gets curr agent

            if current_agent is not None:
                #none = ai agent
                print(f"({self.current_player})'s turn...")

                start_time = time.time()
                move = current_agent.get_move(self.board)
                end_time = time.time()

                
                if self.metrics:
                    agent_type = current_agent.__class__.__name__.lower().replace('agent', '')
                    self.metrics.record_move_time(agent_type, end_time - start_time)
                    # this is for logging ai move time to metrics
            else:  
                move = None 

            # If AI made a move, validate and update board
            if move:
                row, col = move
                if not self.board.make_move(row, col, self.current_player):
                    if not self.quiet:
                        print(f"Invalid move by {self.current_player}!")
                    continue  
                #if ai has moved this validates and updates the gui
                # if move is invalid, prompts agent to try again without switching 
            
                
                if not self.quiet:
                    self.view.display_board(self.board)
                    self.view.display_move(self.current_player, row, col)
                    
                self.switch_player()
                #updates the gui then switches players
        
        
        winner = self.board.get_winner()
        if not self.quiet:
            if winner:
                self.view.display_winner(winner)
            else:
                self.view.display_draw()
        # this determines the winner displ on gui
        return winner
