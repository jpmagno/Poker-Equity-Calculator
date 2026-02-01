import random

# Simplified hand ranges (for now)
# 's' = same suit, 'o' = different suit
RANGES = {
    "tight": [
        "AA", "KK", "QQ", "JJ", "AKs", "AKo"
    ],
    "standard": [
        "AA", "KK", "QQ", "JJ", "TT", "99", "AKs", "AQs", "AJs", "AKo", "AQo"
    ],
    "loose": [
        "AA", "KK", "QQ", "JJ", "TT", "99", "88", "77", "66", "AKs", "AQs", "AJs", "ATs", "KQs", "QJs", "JTs" "AKo", "AQo" 
    ]
}

SUITS = ["s", "h", "d", "c"]

def allSuitedCombos(r1, r2):
    return [f"{r1}{s}{r2}{s}" for s in SUITS]

def allOffsuitCombos(r1, r2):
    combos = []
    for s1 in SUITS:
        for s2 in SUITS:
            if s1 != s2:
                combos.append(f"{r1}{s1}{r2}{s2}")
    return combos

def allPairCombos(r):
    combos = []
    for i in range(len(SUITS)):
        for j in range(i + 1, len(SUITS)):
            combos.append(f"{r}{SUITS[i]}{r}{SUITS[j]}")
    return combos

def expandDescriptortoHands(desc):
    """Converts a descriptor into a list of 4-char hands"""
    if len(desc) == 2:
        r = desc[0]
        return allPairCombos(r)
    
    if len(desc) == 3:
        r1, r2, t = desc[0], desc[1], desc[2]
        if t == "s":
            return allSuitedCombos(r1, r2)
        if t == "o":
            return allOffsuitCombos(r1, r2)
        
    raise ValueError(f"Invalid hand descriptor: {desc}")

def sampleVillainHand(rangeName, deadCards):
    """Pick a villain 2-card hand from the given range, avoiding any deadCards."""
    if rangeName not in RANGES:
        raise ValueError(f"Unknown range: {rangeName}")
    
    dead = set(deadCards)

    while True:
        desc = random.choice(RANGES[rangeName])
        candidates= expandDescriptortoHands(desc)
        hand = random.choice(candidates)

        c1, c2 = hand[:2], hand[2:]
        if c1 not in dead and c2 not in dead and c1 != c2:
            return [c1, c2]