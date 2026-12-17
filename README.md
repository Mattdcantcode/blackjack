# Blackjack: simulator, card counting and card recognition

A Monte Carlo blackjack simulator built from scratch in Python: configurable casino rules,
basic strategy, house-edge estimation with confidence intervals, Hi-Lo card counting,
bet sizing and risk of ruin, plus a computer-vision add-on that reads cards from the
simulator's own GUI.

> Work in progress. See [PROGRESS.md](PROGRESS.md).

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest
```
