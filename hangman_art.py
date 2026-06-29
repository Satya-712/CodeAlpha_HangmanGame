from colorama import Fore, Style

LOGO = Fore.CYAN + Style.BRIGHT + r"""
 _                                             
| |                                            
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __  
| '_ \ / _` | '_ \ / _` | '_ ` _ \ / _` | '_ \ 
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |                      
                   |___/                       
""" + Style.RESET_ALL

STAGES = [
    # Stage 0: 6 lives left (Initial state)
    """
      +---+
      |   |
          |
          |
          |
          |
    =========
    """,
    # Stage 1: 5 lives left (Head)
    """
      +---+
      |   |
      O   |
          |
          |
          |
    =========
    """,
    # Stage 2: 4 lives left (Torso)
    """
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========
    """,
    # Stage 3: 3 lives left (Left Arm)
    """
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========
    """,
    # Stage 4: 2 lives left (Right Arm)
    """
      +---+
      |   |
      O   |
     /|\  |
          |
          |
    =========
    """,
    # Stage 5: 1 life left (Left Leg)
    """
      +---+
      |   |
      O   |
     /|\  |
     /    |
          |
    =========
    """,
    # Stage 6: 0 lives left (Game Over)
    """
      +---+
      |   |
      O   |
     /|\  |
     / \  |
          |
    =========
    """
]