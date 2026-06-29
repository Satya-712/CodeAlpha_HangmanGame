import json
import os
from utils import SUCCESS, ERROR, WARNING, INFO

class PlayerStats:
    """Manages player statistics, scoring, and file persistence via JSON."""
    
    FILE_PATH = "stats.json"

    def __init__(self):
        self.stats = {
            "games_played": 0,
            "won": 0,
            "lost": 0,
            "best_streak": 0,
            "current_streak": 0,
            "high_score": 0
        }
        self.current_score = 0
        self.load_stats()

    def load_stats(self):
        """Loads statistics from the JSON file if it exists."""
        if os.path.exists(self.FILE_PATH):
            try:
                with open(self.FILE_PATH, "r") as file:
                    self.stats = json.load(file)
            except (json.JSONDecodeError, IOError):
                print(ERROR + "Error reading stats file. Starting fresh.")

    def save_stats(self):
        """Saves current statistics to the JSON file."""
        try:
            with open(self.FILE_PATH, "w") as file:
                json.dump(self.stats, file, indent=4)
        except IOError:
            print(ERROR + "Warning: Could not save statistics.")

    def add_score(self, points):
        """Adds points to the current active session score."""
        self.current_score += points

    def record_game(self, won):
        """Updates persistent stats at the end of a game."""
        self.stats["games_played"] += 1
        if won:
            self.stats["won"] += 1
            self.stats["current_streak"] += 1
            if self.stats["current_streak"] > self.stats["best_streak"]:
                self.stats["best_streak"] = self.stats["current_streak"]
        else:
            self.stats["lost"] += 1
            self.stats["current_streak"] = 0
            
        if self.current_score > self.stats["high_score"]:
            self.stats["high_score"] = self.current_score

        self.save_stats()
        self.current_score = 0  # Reset for next game

    def display_stats(self):
        """Prints formatted statistics to the console."""
        played = self.stats["games_played"]
        won = self.stats["won"]
        win_rate = (won / played * 100) if played > 0 else 0.0

        print(INFO + "\n" + "="*30)
        print(INFO + "      PLAYER STATISTICS")
        print(INFO + "="*30)
        print(f"{SUCCESS}Games Played: {played}")
        print(f"{SUCCESS}Games Won: {won}")
        print(f"{ERROR}Games Lost: {self.stats['lost']}")
        print(f"{WARNING}Win Percentage: {win_rate:.2f}%")
        print(f"{INFO}Current Streak: {self.stats['current_streak']}")
        print(f"{INFO}Best Streak: {self.stats['best_streak']}")
        print(f"{SUCCESS}All-Time High Score: {self.stats['high_score']}")
        print(INFO + "="*30 + "\n")