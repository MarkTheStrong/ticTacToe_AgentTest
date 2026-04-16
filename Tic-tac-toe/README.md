-------------------------------
Made By Mark vandenBosch
Last Updated: December 2025
-------------------------------
# Tic-Tac-Toe Ai Comparison

This is a implementation of a Tic-Tac-Toe game in Python. It includes a variety of AI agents such as Minimax, 
Alpha-Beta, and Gemini which are used to play against the user. 
This was done to compare the various AI agents against eachother. 
The game itself can be played in both consol and GUI modes. 

## Features 

- **Play Tic-Tac-Toe**: Play against different AI agents: Minimax, Alpha-Beta, and Gemini
- **Compare Performances**: Compare the performance and the thought process of 
                            the different AI agents against eachother
- **Different Ways to Play**: Play in both the console and GUI modes
- **Benchmark Mode**: Use the benchmark mode to run multiple games at a time and compare the win-loss-draw stats
- **Visualization Options**: Display the move history and game stats from different games.

## Architecture: 

This system consists of 4 main components, as well as a main file:

### Game (`scr/game`)
- Contains the main game logic
- Includes the game logic (rules and such) of TicTacToe breaking down how the game works
- Has the board class which breaks down how the board is made and examined

### Agents (`scr/agent`)
- Contains the logic from all of the AI agents including how their thought process works
- Has all 3 agents as well as the human agent.
- `MinimaxAgent`: Uses the minimax algorithm to make moves
- `AlphaBetaAgent`: uses the alpha-beta pruning algorithm to make moves
- `GeminiAgent`: uses a gemini ai model to make moves (***Note: You need a api key to use)

### Visuilaization (`scr/visualization`) 
- Used to visiualize the game, has both the console view, and the gui options
- Console view offers the textbased interface, where the guiview includes the option of using a graphicial
  interface.

### Utilities (`scr/utils`)
- This component includes the utility classes and functions used throughout the project.
- Includes a logger class used for logging game events
- Metric collector class is used for both collecting and analyzing game metrics (win rates, plotting game stats)
- Logger class provides methods to log game events and retrieve logs.

## Requirements
- annotated-types==0.7.0
- cachetools==5.5.2
- certifi==2025.1.31
- charset-normalizer==3.4.1
- contourpy==1.3.1
- cycler==0.12.1
- fonttools==4.56.0
- google-ai-generativelanguage==0.6.15
- google-api-core==2.24.2
- google-api-python-client==2.165.0
- google-auth==2.38.0
- google-auth-httplib2==0.2.0
- google-generativeai==0.8.4
- googleapis-common-protos==1.69.2
- grpcio==1.71.0
- grpcio-status==1.71.0
- httplib2==0.22.0
- idna==3.10
- kiwisolver==1.4.8
- matplotlib==3.10.1
- networkx==3.4.2
- numpy==2.2.4
- packaging==24.2
- pandas==2.2.3
- pillow==11.1.0
- proto-plus==1.26.1
- protobuf==5.29.4
- pyasn1==0.6.1
- pyasn1_modules==0.4.1
- pydantic==2.10.6
- pydantic_core==2.27.2
- pygame==2.6.1
- pyparsing==3.2.1
- python-dateutil==2.9.0.post0
- python-dotenv==1.0.1
- pytz==2025.1
- requests==2.32.3
- rsa==4.9
- six==1.17.0
- tqdm==4.67.1
- typing_extensions==4.12.2
- tzdata==2025.1
- uritemplate==4.1.1
- urllib3==2.3.0

## Instructions: Basic Start

###  Just starting -> How to start

***Step 1: Install the Depoendencies*** 
```bash
    pip install -r requirements.txt
```
this installs the requirements from the folder so that you dont have to worry about it

***Step 2: Choose a Mode***
```bash
    #option one console game
    python main.py --console 

    #option two gui mode
    python main.py --gui
```
***Step 3: Selecting a Agent*** 
Select a agent form the list or do:
```bash
    python main.py --agent-type <agent-type> --mark <mark> --depth <depth>
```
***Step 4: Play the game or Benchmark Mode***
Choose to either play the game or run benchmark mode 
```bash
    python main.py --benchmark
```


## Project Structure: 

src/
⊢- game/
|   ⊢- __init__.py
|   ⊢- board.py
|   L- tic_tac_toe.py
⊢- agents/
|   ⊢- __init__.py
|   ⊢- minimax_agent.py
|   ⊢- alphabeta_agent.py
|   ⊢- gemini_agent.py
|   L- human_agent.py
⊢- visualization/
|   ⊢- __init__.py
|   ⊢- console_view.py
|   ⊢- gui_view.py
|   L- tree_visualizer.py
⊢- utils/
|   ⊢- __init__.py
|   ⊢- logger.py
|   L- metrics_collector.py
L- main.py

## Limitations:
While the goal of the Tic-Tac-Toe Ai comparison project aims to provide a comprehensive comparison 
of different AI agents there are some limitations to consider. 
Some of these limitations include: a finite amount of AI agents, gamemodes,
visualization, board size, depth and game metrics. 
While these agents provide a good starting point I would love to include more 
models to compare against and see the reasoning that the agents use to play the game.
The visualization is also limited, the option of the console mode- lacks visual elements to understand the game,
I would like to include better options to visualize the game in the console in the future.
The boardsize is also limited I would like to increase the size of the board and change how much it
would take to win, but the thought process of the ai tend to be too large for most pc's to use it within
a decent amount of time. The maximum depth is hardcoded into 9 because of that whihc might not be suffiennt 
for all scenarios but again it could cause the process like testing to take too long.
Finally in the future I would love to program in a way to fully display more game metrics in a easy graph.

