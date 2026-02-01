def breakEvenEquity(pot, callAmount):
    """Break-even equity needed to call.
       pot = amount already in the pot before you call
       callAmount = how much you must call"""
    
    if callAmount <= 0:
        return 0.0
    return callAmount / (pot + callAmount)

def evCall(equity, pot, callAmount):
    """ Expected value (EV) of calling. 
        equity is 0..1
        Returns EV in the same units as pot/callAmount"""
    
    return (equity * pot) - ((1 - equity) * callAmount)