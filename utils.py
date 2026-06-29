import os
import time
import sys
from colorama import Fore, Style, init

# Initialize colorama for cross-platform color support
init(autoreset=True)

# Define color constants
SUCCESS = Fore.GREEN + Style.BRIGHT
ERROR = Fore.RED + Style.BRIGHT
WARNING = Fore.YELLOW + Style.BRIGHT
INFO = Fore.CYAN + Style.BRIGHT
RESET = Style.RESET_ALL

def clear_screen():
    """Clears the console screen across different operating systems."""
    os.system('cls' if os.name == 'nt' else 'clear')

def type_print(text, delay=0.02, color=""):
    """
    Prints text to the console with a typewriter animation effect.
    
    Args:
        text (str): The string to print.
        delay (float): Time in seconds between each character.
        color (str): Colorama color code.
    """
    for char in text:
        sys.stdout.write(color + char + RESET)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def loading_screen(duration=2):
    """Displays a simple animated loading bar."""
    clear_screen()
    print(INFO + "\nInitializing Game Environment...")
    bar_length = 30
    for i in range(bar_length + 1):
        percent = (i / bar_length) * 100
        bar = '█' * i + '-' * (bar_length - i)
        sys.stdout.write(f'\r{WARNING}|{bar}| {percent:.0f}% Complete{RESET}')
        sys.stdout.flush()
        time.sleep(duration / bar_length)
    print("\n")
    time.sleep(0.5)

def get_valid_input(prompt, valid_options=None, is_alpha=False):
    """
    Continuously prompts the user until valid input is provided.
    
    Args:
        prompt (str): The input prompt message.
        valid_options (list): List of allowed string inputs (optional).
        is_alpha (bool): If True, validates for single alphabetic characters.
        
    Returns:
        str: The validated, lowercased string.
    """
    while True:
        user_input = input(INFO + prompt + RESET).strip().lower()
        
        if not user_input:
            print(ERROR + "Input cannot be empty. Please try again.")
            continue
            
        if is_alpha:
            if len(user_input) != 1 or not user_input.isalpha():
                print(ERROR + "Invalid input! Please enter a single alphabetical character.")
                continue
            return user_input
            
        if valid_options and user_input not in valid_options:
            print(ERROR + f"Invalid choice! Please select from {valid_options}.")
            continue
            
        return user_input