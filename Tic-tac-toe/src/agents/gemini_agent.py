import time
import json
import os
import random
import google.generativeai as genai
from dotenv import load_dotenv

class GeminiAgent:

    """-------------------------------
    Name: GeminiAgent
    Params:
        mark (str) - The player's mark ('X' or 'O')
    Desc: An AI agent that uses the Gemini API for move generation.
    ----------------------------------"""
    def __init__(self, mark):
        
        self.mark = mark
        self.opponent_mark = 'O' if mark == 'X' else 'X'
        self.nodes_evaluated = 0  
            #for comparison with other agents

        
        load_dotenv()
        api_key = os.getenv("GEMINI_API_KEY")
        #you have to load the api key from env or config file

        if not api_key:
            try:
                with open("config/gemini_config.json", "r") as f:
                    config = json.load(f)
                    api_key = config.get("api_key")
            except (FileNotFoundError, json.JSONDecodeError):
                pass

        if not api_key:
            print("Warning-> No Gemini API key found. Using random moves instead.")
            self.api_configured = False
            # if no api key is found,random moves will be used so it doesnt crash
        else:
            try:
                genai.configure(api_key=api_key)
                self.model = genai.GenerativeModel("gemini-1.5-pro-latest")
                self.api_configured = True
                print("Woohoo! Gemini API initialized")
            except Exception as e:
                print(f"Error configuring Gemini API-> {e}. Using random moves instead.")
                self.api_configured = False


    """-------------------------------
    Name: get_move
    Params:
        board (Board) - The game board
    Returns:
        tuple - (row, col) representing the move
    Desc: gets a move using the Gemini
    ----------------------------------"""
    def get_move(self, board):
       
        valid_moves = board.get_valid_moves()

        if len(valid_moves) == 1:
            return valid_moves[0]

        if not self.api_configured:
            return random.choice(valid_moves)

        try:
            start_time = time.time()
            board_str = self._board_to_string(board)

            prompt = f"""
            You are playing Tic-Tac-Toe as player: '{self.mark}'.
            The opponent is player: '{self.opponent_mark}'.


            The current board state ({board.size}x{board.size}):
            {board_str}

            Valid moves are: {valid_moves}

            Your task: Select one move from the valid moves list.
            **Respond ONLY with the row,col coordinates from this list. Do not repeat existing moves.**

            Example: 1,2
            """
            # this is the prompt, tells what the player is and what the opponent is, current board and valid moves

            response = self.model.generate_content(prompt)

            if not response or not response.text:
                raise ValueError("Gemini API returned an empty response.")

            response_text = response.text.strip()

            try:
                row_str, col_str = response_text.split(',')
                row = int(row_str.strip())
                col = int(col_str.strip())
                move = (row, col)

                if move in valid_moves:
                    from utils.metrics import MetricsCollector
                    end_time = time.time()
                    MetricsCollector().record_algorithm_stats('gemini', 1, end_time - start_time)
                    print(f"Gemini chose move: {move}")
                    return move
                    # if the move is valid then it reords the move
                else:
                    print(f"Warning-> Gemini returned invalid move: {move}. Using random move instead.")
                    return random.choice(valid_moves)

            except (ValueError, IndexError):
                print(f"Warning-> Couldn't parse Gemini response: '{response_text}'. Using random move instead.")
                return random.choice(valid_moves)
            # couldn't parse the response

        except Exception as e:
            print(f"Warning-> Error using Gemini API: {e}. Using random move instead.")
            return random.choice(valid_moves)
        # if there is just a random error

    """-------------------------------
    Name: _board_to_string
    Params:
        board (Board) - The game board
    Returns:
        str - String representation of the board
    Desc: converts the board to a string
    ----------------------------------"""
    def _board_to_string(self, board):
        board_state = board.get_state()
        result = ""
        for row in range(board.size):
            for col in range(board.size):
                result += board_state[row, col] if board_state[row, col] != ' ' else '-'
                # the result would look like this: XOXOXOXOX with - for empty spaces and \n for new line
            result += "\n"
            
        return result
