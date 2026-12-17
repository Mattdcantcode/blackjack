# Progress

## Status
- **Current milestone:** 0. Setup
- **Current task:** write the first pytest test, first commit, create GitHub repo and push

## Milestones
- [ ] 0. Setup (venv, git, GitHub repo, .gitignore, README stub, one passing test)
- [ ] 1. Cards and hands
- [ ] 2. Round engine
- [ ] 3. Basic strategy and house edge
- [ ] 4. Hi-Lo counting
- [ ] 5. Betting and bankroll
- [ ] 6. GUI
- [ ] 7. Vision pipeline
- [ ] 8. Stretch: webcam
- [ ] 9. Polish

## Key decisions
- 2026-12-17: Project lives in `C:\Users\Mattd\code\blackjack`, outside OneDrive (the venv's many files and `.git` don't play well with sync) and outside the `Coding` repo (its own public repo).
- 2026-12-17: `src/` layout (`src/blackjack/`) so tests import the package the same way a user would, not by accident from the working directory. pytest finds it via `pythonpath = ["src"]` in `pyproject.toml`.
- 2026-12-17: Time budget is open-ended, so stretch goals (DP basic strategy, webcam) are in scope, but each milestone is finished and committed before the next starts.

## Results
(none yet)

## Environment
- Python 3.12.10, venv in `.venv`, pytest 9.2
- git 2.55, GitHub CLI logged in as Mattdcantcode
