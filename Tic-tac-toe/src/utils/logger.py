import os
import time
from datetime import datetime


# this is a logger class to keep track of the game
class Logger:
    _instance = None
    
    
    def __new__(cls, filename=None):
        if cls._instance is None:
            cls._instance = super(Logger, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    

    def __init__(self, filename=None):
        if not self._initialized:
            self._initialized = True
            self.logs = []
            
           
            os.makedirs("logs", exist_ok=True)
            #creates a log file if it doesnt exist
            
            if filename is None:
                self.filename = f"logs/game_log_{time.strftime('%Y%m%d_%H%M%S')}.txt"
            else:
                self.filename = f"logs/{filename}"
    

    """---------------------------
    Name: log
    Params:
        message (str) - The message to log
    Returns:
        str - The logged message
    ---------------------------"""
    def log(self, message):
        
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] {message}"
        self.logs.append(log_entry)

        # gets the timestamp and the message (which is the move)
        
        
        with open(self.filename, "a") as f:
            f.write(log_entry + "\n")
            # writes it
        
        return log_entry
    

    """---------------------------
    Name: get_logs
    Returns:
        List - List of log entries
    ---------------------------"""
    def get_logs(self):
        return self.logs
    
    # just clears all logs
    def clear(self):
        self.logs = []