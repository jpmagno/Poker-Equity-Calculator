import random
import eval7
from src.deck import createDeck, removeCards, dealCards
from src.ranges import sampleVillainHand

def runSimulation(heroCards, numSims = 10000, rangeName="standard", boardCards=None):
    """Monte Carlo quity simulation for Hero vs 1 Villain sampled from a range. Uses eval7 to evaluate poker hands."""
    if boardCards is None:
        boardCards = []

    heroWins = 0 
    ties = 0

    heroEvalCards = [eval7.Card(c) for c in heroCards]

    for _ in range(numSims):
        deadCards = heroCards + boardCards

        deck = createDeck()
        deck = removeCards(deck, deadCards)

        # Sample villain from chosen range, avoiding hero cards
        villainCards = sampleVillainHand(rangeName, deadCards=deadCards)

        # Removes villain cards from deck
        deck = removeCards(deck, heroCards)

        # Fill remaining board cards up to 5
        missing = 5 - len(boardCards)
        randomBoard = dealCards(deck, missing)
        fullBoard = boardCards + randomBoard

        villainEvalCards = [eval7.Card(c) for c in villainCards]
        boardEvalCards = [eval7.Card(c) for c in fullBoard]

        heroScore = eval7.evaluate(heroEvalCards + boardEvalCards)
        villainScore = eval7.evaluate(villainEvalCards + boardEvalCards)

        if heroScore > villainScore:
            heroWins += 1
        elif heroScore == villainScore:
            ties += 1
    
    equity = (heroWins + ties / 2) / numSims
    return equity