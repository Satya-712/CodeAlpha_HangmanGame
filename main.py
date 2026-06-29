"""
CodeAlpha_HangmanGame
Author: [Your Name]
Objective: A professional, interactive, console-based Hangman game.
"""

from utils import clear_screen, type_print, get_valid_input, loading_screen, INFO, WARNING
from hangman_art import LOGO
from score import PlayerStats
from game import HangmanGame

def main_menu():
    """Displays the main menu and handles routing."""
    stats_manager = PlayerStats()
    loading_screen(1.5)
    
    while True:
        clear_screen()
        print(LOGO)
        print(INFO + "="*40)
        print(WARNING + "              MAIN MENU")
        print(INFO + "="*40)
        print("1. Play Hangman")
        print("2. View Statistics")
        print("3. Game Rules")
        print("4. Exit")
        print(INFO + "="*40)
        
        choice = get_valid_input("Select an option (1-4): ", ["1", "2", "3", "4"])
        
        if choice == "1":
            play_again = True
            while play_again:
                game = HangmanGame(stats_manager)
                game.play()
                retry = get_valid_input("\nDo you want to play again? (y/n): ", ["y", "n"])
                play_again = (retry == 'y')
                
        elif choice == "2":
            clear_screen()
            stats_manager.display_stats()
            input(WARNING + "Press Enter to return to the main menu...")
            
        elif choice == "3":
            clear_screen()
            print(INFO + "=== GAME RULES ===")
            print("- Guess the hidden word by suggesting letters.")
            print("- You have 6 lives (maximum incorrect guesses).")
            print("- Correct guess: +10 points.")
            print("- Incorrect guess: -2 points and lose a life.")
            print("- Use '?' for a hint (-5 points).")
            print("- Win Bonus: +50 points.")
            print("\nDifficulty Modifiers:")
            print("- Easy: 2 letters revealed automatically.")
            print("- Hard: Only words longer than 7 characters.")
            print("\n")
            input(WARNING + "Press Enter to return to the main menu...")
            
        elif choice == "4":
            clear_screen()
            type_print("Thank you for playing CodeAlpha Hangman! Goodbye.", color=INFO)
            break

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\n" + WARNING + "Game interrupted by user. Exiting safely...")