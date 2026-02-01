import streamlit as st

from src.deck import parseHand, parseBoard, checkForDuplicates
from src.simulator import runSimulation
from src.ev import breakEvenEquity, evCall

st.set_page_config(page_title="Poker Equity + EV Calculator", layout="centered")

st.title("Poker Equity + EV Calculator")
st.caption("Monte Carlo equity vs a villain range, optional board cards, plus pot-odds EV.")

# ---------- Inputs ----------
with st.expander("Inputs", expanded=True):
    col1, col2 = st.columns(2)

    with col1:
        heroInput = st.text_input("Hero hand", value="AsKh")
        rangeName = st.selectbox("Villain range", ["tight", "standard", "loose"], index=1)
        sims = st.number_input("Simulations", min_value=1000, max_value=200000, value=30000, step=1000)

    with col2:
        boardInput = st.text_input("Board (optional)", value="")
        pot = st.number_input("Pot (before call)", min_value=0.0, value=0.0, step=1.0)
        callAmount = st.number_input("Call amount", min_value=0.0, value=0.0, step=1.0)

calculate = st.button("Calculate", type="primary")

# ---------- Helpers ----------
def buildCliCommand(hero, rng, board, sims, pot, callAmt):
    cmd = f"python app.py --hero {hero} --range {rng} --sims {sims}"
    if board:
        cmd += f" --board {board}"
    if pot > 0 and callAmt > 0:
        cmd += f" --pot {pot} --call {callAmt}"
    return cmd

# ---------- Run ----------
if calculate:
    heroStr = heroInput.strip()
    boardStr = boardInput.strip()

    try:
        heroCards = parseHand(heroStr)
        boardCards = parseBoard(boardStr)
        checkForDuplicates(heroCards + boardCards, "hero+board")

        with st.spinner("Running simulation..."):
            equity = runSimulation(heroCards, int(sims), rangeName, boardCards)

        st.subheader("Results")

        # Key metrics
        m1, m2, m3 = st.columns(3)
        m1.metric("Equity", f"{equity:.3f}")
        m2.metric("Range", rangeName)
        m3.metric("Sims", f"{int(sims):,}")

        # Details
        with st.expander("Details", expanded=True):
            st.write(f"**Hero:** {heroCards}")
            st.write(f"**Board:** {boardCards if boardCards else '(none)'}")

        # EV section
        if pot > 0 and callAmount > 0:
            be = breakEvenEquity(pot, callAmount)
            ev = evCall(equity, pot, callAmount)

            st.subheader("Pot Odds + EV")
            e1, e2, e3 = st.columns(3)
            e1.metric("Break-even equity", f"{be:.3f}")
            e2.metric("EV(call)", f"{ev:.2f}")
            e3.metric("Edge", f"{(equity - be):.3f}")

            if ev > 0:
                st.success("Recommendation: CALL ✅")
            else:
                st.warning("Recommendation: FOLD ❌")
        else:
            st.info("Enter Pot and Call amount to compute EV and get a call/fold recommendation.")

        # Reproducible CLI command
        st.subheader("Reproduce via CLI")
        cli = buildCliCommand(heroStr, rangeName, boardStr, int(sims), pot, callAmount)
        st.code(cli, language="bash")

    except Exception as e:
        st.error(str(e))
