import random

RANKS = ['2', '3', '4', '5', '6', '7', '8', '9', 'T', 'J', 'Q', 'K', 'A']
SUITS = ['h', 'd', 'c', 's']

VALID_RANKS = set(RANKS)
VALID_SUITS = set(SUITS)

def isValidCard(card):
    return len(card) == 2 and card[0] in VALID_RANKS and card[1] in VALID_SUITS

def checkForDuplicates(cards, label="cards"):
    if len(cards) != len(set(cards)):
        raise ValueError(f"Duplicate card detecteed in {label}: {cards}")

def createDeck():
    """Creates a deck of 52 cards with strings like 'Kh', 'Js'."""
    return [r + s for r in RANKS for s in SUITS]

def parseHand(hand_str):
    """Converts a string like '8d2c' into ['8d', '2c']."""
    if len(hand_str) != 4:
        raise ValueError("Hand must be 4 characters.")
    cards = [hand_str[:2], hand_str[2:]]
    for c in cards:
        if not isValidCard(c):
            raise ValueError(f"Invalid card in hero hand: {c}")
    checkForDuplicates(cards, "hero hand")
    return cards

def parseBoard(board_str):
    """Converts a string like 'Ks9c3d' into ['Ks', '9c', '3d'].
       Accepts 0, 6, 8, or 10 characters (0, 3, 4, or 5 cards)."""
    if board_str is None or board_str == "":
        return []
    
    if len(board_str) not in (6, 8, 10):
        raise ValueError("Board must be 6, 8, or 10 characters")
    
    cards = [board_str[i:i+2] for i in range(0, len(board_str), 2)]
    for c in cards:
        if not isValidCard(c):
            raise ValueError(f"Invalid card on board: {c}")
    checkForDuplicates(cards, "board")
    return cards

def removeCards(deck, cards):
    """Removes specified cards from the deck"""
    return [card for card in deck if card not in cards]

def dealCards(deck, n):
    """Deal n random cards from the deck"""
    return random.sample(deck, n)

