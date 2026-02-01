# Poker Equity + EV Calculator (Monte Carlo)

A Python tool that estimates **poker hand equity** using **Monte Carlo simulation** against opponent ranges (tight/standard/loose), with optional **flop/turn/river** board input. It also computes **pot odds** and **EV(call)** to support simple call/fold decisions.

This project focuses on **decision-making under uncertainty** using probabilistic simulation and clean software structure.

---

## Features

- **Equity estimation (Hero vs 1 Villain)** using Monte Carlo simulation  
- **Villain ranges**: `tight`, `standard`, `loose` (card-combo sampling, no overlap)
- **Board support**:
  - Flop (3 cards), Turn (4 cards), River (5 cards)
- **EV + pot odds**:
  - Break-even equity
  - EV(call)
  - Call/Fold recommendation (simple model)
- **Two interfaces**:
  - CLI (`app.py`)
  - Streamlit UI (`ui.py`)

---

## Tech Stack

- Python
- `eval7` (poker hand evaluation)
- Streamlit (UI)

---

## Setup

### 1) Create and activate a virtual environment (recommended)

**Windows (PowerShell):**
```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
