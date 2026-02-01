import argparse
from src.deck import parseHand, parseBoard
from src.deck import checkForDuplicates
from src.simulator import runSimulation
from src.ev import breakEvenEquity, evCall

def main():
    parser = argparse.ArgumentParser(description="Poker Equity Calculator")
    parser.add_argument("--hero", required=True, help="Hero hand")
    parser.add_argument("--sims", type=int, default=10000, help="Number of simulations")
    parser.add_argument("--range", dest="rangeName", default="standard",
                        choices=["tight", "standard", "loose"],
                        help="Villain range: tight, standard, or loose")
    parser.add_argument("--board", default="", help="Optional board cards (flop/turn/river)")
    parser.add_argument("--pot", type=float, default=0.0, help="Pot size before call")
    parser.add_argument("--call", dest="callAmount", type=float, default=0.0, help="Amount you must call")
    parser.add_argument("--quiet", action="store_true", help="Print only equity/EV summary")

    args = parser.parse_args()

    heroCards = parseHand(args.hero)
    boardCards = parseBoard(args.board)

    checkForDuplicates(heroCards + boardCards, "hero+board")

    equity = runSimulation(heroCards, args.sims, args.rangeName, boardCards)

    if not args.quiet:
        print(f"Hero hand: {heroCards}")
        print(f"Villain range: {args.rangeName}")
        print(f"Board: {boardCards}")
        print(f"Simulations: {args.sims}")
    
    print(f"Estimated equity: {equity:.3f}")

    if args.pot > 0 and args.callAmount > 0:
        be = breakEvenEquity(args.pot, args.callAmount)
        ev = evCall(equity, args.pot, args.callAmount)

        print(f"Pot (before call): {args.pot}")
        print(f"Call amount: {args.callAmount}")
        print(f"Break-even equity: {be:.3f}")

        print(f"EV(call): {ev:.2f}")

        if equity > be and ev > 0:
            print("Recommendation: CALL")
        else:
            print("Recommendation: FOLD")

if __name__ == "__main__":
    main()