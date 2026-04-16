import pygame
import time
import sys

class GUIView:
    def __init__(self, game):
        # for gui of the game
        
        
        pygame.init()
        # Initialize Pygame

        
        self.game = game
        # game instance
        
        
        self.cell_size = 100
        self.width = 600
        self.height = 600
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Tic-Tac-Toe")
        # sets up the display


        # -------------------
        # Colors | Fonts | Board Size ------------------------
        # -------------------
        self.BLACK = (0, 0, 0)
        self.WHITE = (255, 255, 255)
        self.RED = (255, 0, 0)
        self.GREEN = (0, 255, 0)
        self.BLUE = (0, 0, 255)
        self.GRAY = (200, 200, 200)
        self.font = pygame.font.SysFont(None, 40)
        self.board_size = game.board.size


    """---------------------------
    Name: display_board
    Desc: Displays the board using pygame and keeps the game responsive.
    ---------------------------"""
    def display_board(self):
        self.cell_size = min(self.width, self.height) // self.board_size
        self.screen.fill(self.WHITE)

        
        # -------------------
        # Draws grid lines -----------------------------------------
        # -------------------
        for i in range(1, self.board_size):
            pygame.draw.line(self.screen, self.BLACK, (i * self.cell_size, 0), (i * self.cell_size, self.board_size * self.cell_size), 2)
            pygame.draw.line(self.screen, self.BLACK, (0, i * self.cell_size), (self.board_size * self.cell_size, i * self.cell_size), 2)

        
        # -------------------
        # Draws X's and O's -----------------------------------------
        # -------------------   
        board_state = self.game.board.get_state()
        for row in range(self.board_size):
            for col in range(self.board_size):
                if board_state[row, col] == 'X':
                    self._draw_x(row, col)
                elif board_state[row, col] == 'O':
                    self._draw_o(row, col)

        pygame.display.flip()
        # ensures display updates

    """---------------------------
    Name: display_move
    Params: 
        mark (str) - Player's mark ('X' or 'O')
        row (int) - Row index (int)
        col (int) - Column index (int)
    Desc: Displays a move using pygame.
    ---------------------------"""
    def display_move(self, mark, row, col):
        rect = pygame.Rect(col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size)
        pygame.draw.rect(self.screen, self.GRAY, rect)

        if mark == 'X':
            self._draw_x(row, col)
        else:
            self._draw_o(row, col)

        pygame.display.flip()
        time.sleep(0.3)
        # pauses for 0.3 seconds to show move


    # -------------------
    # Displays winner or draw -----------------------------------------
    # -------------------

    """---------------------------
    Name: display_winner
    Params: 
        mark (str) - Player's mark ('X' or 'O')
    Desc: Displays the winner using pygame.
    ---------------------------"""
    def display_winner(self, mark):
        text = self.font.render(f"Player {mark} wins!", True, self.GREEN)
        text_rect = text.get_rect(center=(self.width // 2, self.height - 30))
        self.screen.blit(text, text_rect)
        pygame.display.flip()

        self._wait_for_exit(3)

    """---------------------------
    Name: display_draw
    Desc: Displays a draw using pygame.
    ---------------------------"""
    def display_draw(self):
        text = self.font.render("Game ended in a draw!", True, self.BLUE)
        text_rect = text.get_rect(center=(self.width // 2, self.height - 30))
        self.screen.blit(text, text_rect)
        pygame.display.flip()

        self._wait_for_exit(3)

    # -------------------
    # Draws X's and O's -----------------------------------------
    # -------------------

    """---------------------------
    Name: _draw_x
    Params: 
        row (int) - Row index (int)
        col (int) - Column index (int)
    Desc: Draws an X on the board.
    ---------------------------"""
    def _draw_x(self, row, col):
        x = col * self.cell_size
        y = row * self.cell_size
        padding = self.cell_size // 4
        pygame.draw.line(self.screen, self.RED, (x + padding, y + padding), (x + self.cell_size - padding, y + self.cell_size - padding), 3)
        pygame.draw.line(self.screen, self.RED, (x + self.cell_size - padding, y + padding), (x + padding, y + self.cell_size - padding), 3)


    """---------------------------
    Name: _draw_o
    Params: 
        row (int) - Row index (int)
        col (int) - Column index (int)
    Desc: Draws an O on the board.
    ---------------------------"""
    def _draw_o(self, row, col):
        """Draw an O on the board."""
        x = col * self.cell_size + self.cell_size // 2
        y = row * self.cell_size + self.cell_size // 2
        radius = self.cell_size // 2 - self.cell_size // 5
        pygame.draw.circle(self.screen, self.BLUE, (x, y), radius, 3)



    """---------------------------
    Name: _wait_for_exit
    Params: 
        seconds (int) - Number of seconds to wait before exiting (default: None)
    Desc: Keeps Pygame responsive and waits for user action or timeout.
    ---------------------------"""
    def _wait_for_exit(self, seconds=None):
        start_time = time.time()

        while True:
            if seconds is not None and time.time() - start_time > seconds:
                break

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                    return

            pygame.time.delay(50)
            #reduces CPU overload

    """---------------------------
    Name: run_main_loop
    Desc: Main event loop to keep the game responsive and allow user interaction.
    ---------------------------"""
    def run_main_loop(self):
        running = True
        self.display_board()  
        # draws board at start

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    x, y = pygame.mouse.get_pos()
                    col = x // self.cell_size
                    row = y // self.cell_size
                    self.handle_click(row, col)
                    # Handle player's move by converting mouse position to board coordinates

            pygame.time.delay(50)
            #reduces CPU overload again



    """---------------------------
    Name: handle_click
    Params: 
        row (int) - Row index (int)
        col (int) - Column index (int)
    Desc: Handles a player's move when they click on a cell.
    ---------------------------"""
    def handle_click(self, row, col):
        if self.game.board.is_valid_move(row, col):
            current_player = self.game.current_player
            # gets player from instance

            self.game.board.make_move(row, col, current_player)
            self.display_board()

            
            if self.game.board.is_game_over():
                winner = self.game.board.get_winner()
                if winner:
                    self.display_winner(winner)
                else:
                    self.display_draw()
                return
            #checks if game is over if so displays winner if not displays draw

           
            self.game.switch_player()
            #switches player if valid move

            #---------------------------
            # AI MOVE ------------------------------------------------------
            #---------------------------
            ai_agent = self.game.get_current_agent()
            if ai_agent:
                pygame.time.delay(500)
                # this is a delay to allow the ai to think and for a better look
                ai_move = ai_agent.get_move(self.game.board)
                self.game.board.make_move(ai_move[0], ai_move[1], self.game.current_player)
                self.display_board()

                
                if self.game.board.is_game_over():
                    winner = self.game.board.get_winner()
                    if winner:
                        self.display_winner(winner)
                    else:
                        self.display_draw()
                    return
                # checks if game is over and ai won


                self.game.switch_player()
                #switches player back to human
