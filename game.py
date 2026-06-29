import random
import time
from words import WORD_CATEGORIES
from hangman_art import STAGES, LOGO
from utils import clear_screen, type_print, get_valid_input, SUCCESS, ERROR, WARNING, INFO

class HangmanGame:
    """Core Hangman Game Class containing the game loop and logic."""
    
    MAX_LIVES = 6
    PTS_CORRECT = 10
    PTS_WRONG = -2
    PTS_WIN = 50
    PTS_HINT = -5

    def __init__(self, stats_manager):
        self.stats = stats_manager
        self.word = ""
        self.category = ""
        self.difficulty = ""
        self.guessed_letters = set()
        self.incorrect_guesses = 0
        self.start_time = 0
        self.hints_used = 0

    def setup_game(self):
        """Initializes game variables based on user preferences."""
        clear_screen()
        print(LOGO)
        
        # Difficulty Selection
        print(INFO + "\nSelect Difficulty:")
        print("1. Easy (Provides 2 free letters)")
        print("2. Medium (Standard rules)")
        print("3. Hard (Words over 7 letters only)")
        
        diff_choice = get_valid_input("Enter choice (1/2/3): ", ["1", "2", "3"])
        diff_map = {"1": "easy", "2": "medium", "3": "hard"}
        self.difficulty = diff_map[diff_choice]

        # Category Selection
        print(INFO + "\nSelect Category:")
        categories = list(WORD_CATEGORIES.keys())
        for idx, cat in enumerate(categories, 1):
            print(f"{idx}. {cat.capitalize()}")
        
        cat_choice = get_valid_input(
            f"Enter choice (1-{len(categories)}): ", 
            [str(i) for i in range(1, len(categories) + 1)]
        )
        self.category = categories[int(cat_choice) - 1]
        
        self._select_word()
        self.guessed_letters.clear()
        self.incorrect_guesses = 0
        self.hints_used = 0
        
        # Apply easy difficulty modifiers
        if self.difficulty == "easy":
            unique_chars = list(set(self.word))
            random.shuffle(unique_chars)
            for char in unique_chars[:2]:
                self.guessed_letters.add(char)

    def _select_word(self):
        """Selects a word based on category and difficulty constraints."""
        word_list = WORD_CATEGORIES[self.category]
        if self.difficulty == "hard":
            word_list = [w for w in word_list if len(w) > 7]
        self.word = random.choice(word_list)

    def display_board(self):
        """Renders the current game state to the terminal."""
        clear_screen()
        print(LOGO)
        print(WARNING + STAGES[self.incorrect_guesses])
        
        display_word = " ".join([char if char in self.guessed_letters else "_" for char in self.word])
        
        print(INFO + f"Category: {self.category.capitalize()} | Difficulty: {self.difficulty.capitalize()}")
        print(SUCCESS + f"\nWord: {display_word}\n")
        print(WARNING + f"Lives remaining: {self.MAX_LIVES - self.incorrect_guesses}")
        print(INFO + f"Score: {self.stats.current_score}")
        print(ERROR + f"Guessed Letters: {', '.join(sorted(self.guessed_letters))}\n")

    def use_hint(self):
        """Reveals an un-guessed letter at the cost of points."""
        unguessed = [c for c in self.word if c not in self.guessed_letters]
        if unguessed:
            hint_char = random.choice(unguessed)
            self.guessed_letters.add(hint_char)
            self.stats.add_score(self.PTS_HINT)
            self.hints_used += 1
            type_print(f"Hint used! '{hint_char}' is in the word. (-5 pts)", color=WARNING)
            time.sleep(1.5)

    def play(self):
        """Main game execution loop."""
        self.setup_game()
        self.start_time = time.time()
        
        while self.incorrect_guesses < self.MAX_LIVES:
            self.display_board()
            
            # Check for win condition before asking for input
            if all(char in self.guessed_letters for char in self.word):
                self._handle_win()
                return

            print(INFO + "Type '?' to use a hint (-5 pts).")
            guess = get_valid_input("Guess a letter: ", is_alpha=False)
            
            if guess == '?':
                self.use_hint()
                continue
                
            if len(guess) != 1 or not guess.isalpha():
                print(ERROR + "Invalid input! Please enter a single alphabetical character.")
                time.sleep(1)
                continue

            if guess in self.guessed_letters:
                print(WARNING + f"You already guessed '{guess}'! Try another.")
                time.sleep(1)
                continue

            self.guessed_letters.add(guess)

            if guess in self.word:
                print(SUCCESS + f"Great! '{guess}' is in the word.")
                self.stats.add_score(self.PTS_CORRECT)
            else:
                print(ERROR + f"Wrong! '{guess}' is not in the word.")
                self.incorrect_guesses += 1
                self.stats.add_score(self.PTS_WRONG)
            
            time.sleep(1)

        self._handle_loss()

    def _handle_win(self):
        """Processes logic for winning the game."""
        duration = round(time.time() - self.start_time)
        self.stats.add_score(self.PTS_WIN)
        self.display_board()
        type_print(f"Congratulations! You guessed '{self.word}' correctly!", color=SUCCESS)
        type_print(f"Time taken: {duration} seconds.", color=INFO)
        type_print(f"Final Score: {self.stats.current_score}", color=SUCCESS)
        self.stats.record_game(won=True)

    def _handle_loss(self):
        """Processes logic for losing the game."""
        self.display_board()
        type_print("GAME OVER!", color=ERROR)
        type_print(f"The correct word was: {self.word.upper()}", color=SUCCESS)
        type_print(f"Final Score: {self.stats.current_score}", color=INFO)
        self.stats.record_game(won=False)