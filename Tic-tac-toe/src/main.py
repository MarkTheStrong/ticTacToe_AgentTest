import time
import pygame
import sys
from game.game import TicTacToe
from agents.human_agent import HumanAgent
from agents.minimax_agent import MinimaxAgent
from agents.alphabeta_agent import AlphaBetaAgent
from agents.gemini_agent import GeminiAgent
from utils.logger import Logger
from utils.metrics import MetricsCollector
from visualization.console_view import ConsoleView
from visualization.gui_view import GUIView
from visualization.tree_visualizer import TreeVisualizer




"""-------------------------------------------------
Name: get_agent
Params:
    agent_type (str): The type of agent to create ('human', 'minimax', 'alphabeta', 'gemini')
    mark (str): The player's mark ('X' or 'O')
    depth (int): Maximum search depth for the minimax algorithm (default: 9)
Returns:
    Agent: An instance of the selected agent class'
-------------------------------------------------"""

def get_agent(agent_type, mark, depth=9):
    if agent_type == 'human':
        return HumanAgent(mark)
    elif agent_type == 'minimax':
        return MinimaxAgent(mark, depth)
    elif agent_type == 'alphabeta':
        return AlphaBetaAgent(mark, depth)
    elif agent_type == 'gemini':
        return GeminiAgent(mark)
    else:
        raise ValueError(f"Unknown agent type: {agent_type}")

"""-------------------------------------------------
Name: main
Desc: Main function to start the Tic-Tac-Toe game with user-selected options.
-------------------------------------------------"""
def main():
    

    print("\n------------- Welcome to Tic-Tac-Toe with AI! -------------")
    
# ------------------
# Game Modes | Visualization Modes | Board Size | AI Depth ------------------------
# ------------------
    print("\nSelect Game Mode:")
    print("1:  Human vs Minimax")
    print("2:  Human vs Alpha-Beta")
    print("3:  Human vs Gemini")
    print("4:  Minimax vs Alpha-Beta")
    print("5:  AI vs AI (Custom)")
    print("6:  Benchmark Mode")
    
    mode = int(input("\nEnter mode (1-6): "))

    
    print("\nSelect Visualization Mode:")
    print("1: Console Mode")
    print("2: GUI Mode")
    
    viz_choice = int(input("\nEnter visualization mode (1 for Console, 2 for GUI): "))
    viz = 'console' if viz_choice == 1 else 'gui'
    # visualization

    size = int(input("\nEnter board size (3 for 3x3, 5 for 5x5): "))
    # board size

    depth = 9  # Default depth
    if mode in [1, 2, 4, 5]:  # AI-related modes
        depth = int(input("\nEnter AI search depth (default: 9): "))
    # ai depth

    
    logger = Logger("game_log.txt")
    metrics = MetricsCollector()
    # initialize logger and metrics

    if viz == 'console':
        view = ConsoleView()
    else:
        print("Launching Pygame GUI...")
        pygame.init()  # ✅ Initialize Pygame
        game_stub = TicTacToe(board_size=size)
        # Create a stub game instance

        view = GUIView(game_stub)
        # Launch Pygame GUI

    #visualization choice

    tree_viz = TreeVisualizer() if mode in [1, 2, 4, 5] else None
    #tree node visualization


    # ------------------ 
    # agent setup based on mode choices ------------------------
    # ------------------
    if mode == 1:  
        agent1 = HumanAgent('X')
        agent2 = MinimaxAgent('O', depth)
        # human vs minimax

    elif mode == 2:
        agent1 = HumanAgent('X')
        agent2 = AlphaBetaAgent('O', depth)
        # human vs alphabeta

    elif mode == 3:
        agent1 = HumanAgent('X')
        agent2 = GeminiAgent('O')
        # human vs gemini
    
    elif mode == 4: 
        agent1 = MinimaxAgent('X', depth)
        agent2 = AlphaBetaAgent('O', depth)
        # minimax vs alphabeta
        
    elif mode == 5:
        valid_choices = ['minimax', 'alphabeta', 'gemini']
        
        player1 = input("\nSelect AI for Player 1 (X) [minimax / alphabeta / gemini]: ").strip().lower()
        while player1 not in valid_choices:
            print("❌ Invalid choice! Please select from minimax, alphabeta, or gemini.")
            player1 = input("Select AI for Player 1 (X): ").strip().lower()

        player2 = input("\nSelect AI for Player 2 (O) [minimax / alphabeta / gemini]: ").strip().lower()
        while player2 not in valid_choices:
            print("❌ Invalid choice! Please select from minimax, alphabeta, or gemini.")
            player2 = input("Select AI for Player 2 (O): ").strip().lower()

        agent1 = get_agent(player1, 'X', depth)
        agent2 = get_agent(player2, 'O', depth)
        #custom ai vs ai 
        
    elif mode == 6:
        run_benchmark(size, depth, logger, metrics, view)
        #benchmark mode
        return

    # ------------------
    # create and start game ------------------------
    # ------------------

    game = TicTacToe(board_size=size, agent1=agent1, agent2=agent2, 
                     view=view, metrics=metrics, tree_viz=tree_viz)

    if viz == 'gui':
        # Launch Pygame GUI
        view.game = game
        view.run_main_loop()
    else:
        winner = game.play()

        
        if winner is None:
            logger.log("Game ended in a draw")
        else:
            logger.log(f"Winner: {winner}")
        #log the results

        
        metrics.save_to_file(f"results/metrics/game_{time.strftime('%Y%m%d_%H%M%S')}.json")
        #saving metrics

        print("\nGame Statistics:")
        print(f"Total nodes evaluated by Minimax: {metrics.get_nodes_evaluated('minimax')}")
        print(f"Total nodes evaluated by Alpha-Beta: {metrics.get_nodes_evaluated('alphabeta')}")
        print(f"Execution time for Minimax: {metrics.get_execution_time('minimax'):.4f} seconds")
        print(f"Execution time for Alpha-Beta: {metrics.get_execution_time('alphabeta'):.4f} seconds")

    
    if viz == "gui":
        print("Game over. Close the Pygame window to exit.")
        pygame.quit()
        sys.exit()  
    # Ensures the program exits cleanly


"""----------------------------------------
Name: run_benchmark
Params:
    size - Size of the board (3 for 3x3, 5 for 5x5)
    depth - AI depth
    logger - Logger object
    metrics - MetricsCollector object
    view - GUIView object
Desc: Run multiple games to benchmark the different AI algorithms
----------------------------------------"""
def run_benchmark(size, depth, logger, metrics, view):
    print(f"\n...Running benchmark on {size}x{size} board...")

    ai_combinations = [
        ('minimax', 'minimax'),
        ('alphabeta', 'alphabeta'),
        ('minimax', 'alphabeta'),
        ('minimax', 'gemini'),
        ('alphabeta', 'gemini')
    ]

    benchmark_results = []
    for ai1, ai2 in ai_combinations:
        print(f"\n...Testing {ai1} (X) vs {ai2} (O)...")
        wins = {'X': 0, 'O': 0, 'draw': 0}

        for _ in range(10): 
            metrics.reset()
            agent1 = get_agent(ai1, 'X', depth)
            agent2 = get_agent(ai2, 'O', depth)

            game = TicTacToe(board_size=size, agent1=agent1, agent2=agent2, 
                             view=view, metrics=metrics, tree_viz=None, quiet=True)

            winner = game.play()
            if winner:
                wins[winner] += 1
            else:
                wins['draw'] += 1

        benchmark_results.append((ai1, ai2, wins))
        #runs 10 games

    print("\n Benchmark Results:")
    for ai1, ai2, wins in benchmark_results:
        print(f"{ai1} (X) vs {ai2} (O): {wins['X']} Wins | {wins['O']} Wins | {wins['draw']} Draws")

if __name__ == "__main__":
    main()
