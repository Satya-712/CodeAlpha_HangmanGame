"""
Module containing the categorized word banks for the Hangman game.
Each category contains strictly 20 or more words.
"""

WORD_CATEGORIES = {
    "animals": [
        "elephant", "giraffe", "kangaroo", "hippopotamus", "chimpanzee",
        "rhinoceros", "alligator", "crocodile", "porcupine", "chameleon",
        "platypus", "orangutan", "armadillo", "wolverine", "woodpecker",
        "tarantula", "centipede", "flamingo", "hedgehog", "sloth"
    ],
    "countries": [
        "argentina", "australia", "brazil", "canada", "denmark",
        "egypt", "france", "germany", "hungary", "india",
        "japan", "madagascar", "mexico", "netherlands", "portugal",
        "singapore", "switzerland", "thailand", "venezuela", "zimbabwe"
    ],
    "programming": [
        "python", "javascript", "polymorphism", "inheritance", "encapsulation",
        "algorithm", "database", "framework", "compiler", "debugging",
        "recursion", "iteration", "variable", "function", "dictionary",
        "backend", "frontend", "repository", "middleware", "deployment"
    ],
    "fruits": [
        "apple", "banana", "watermelon", "pineapple", "strawberry",
        "blueberry", "pomegranate", "cantaloupe", "grapefruit", "cranberry",
        "blackberry", "raspberry", "tangerine", "nectarine", "coconut",
        "apricot", "avocado", "papaya", "mango", "lychee"
    ],
    "sports": [
        "basketball", "football", "volleyball", "tennis", "badminton",
        "gymnastics", "swimming", "athletics", "wrestling", "boxing",
        "cricket", "baseball", "rugby", "hockey", "snowboarding",
        "skateboarding", "cycling", "archery", "fencing", "marathon"
    ]
}