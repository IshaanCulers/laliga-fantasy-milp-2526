LaLiga Fantasy 2025-26 Squad Optimizer

This Python script uses scipy.optimize.milp to select a 14-player 2025-26 LaLiga Fantasy squad (11 starters and 3 bench players) from merged FútbolFantasy points and FBref stats. It maximizes Starting XI PPG under a EUR 100.00M budget, a 4-4-2 starting formation, a 4-player cap per club, wingers mapped from MID to FWD, and linearized 2x captaincy (c_i <= y_i <= x_i).

- Total squad cost is EUR 100.00M of EUR 100.00M (EUR 94.81M for starters, EUR 5.19M for bench, EUR 0.00M slack).
- Starting XI PPG is 61.44 raw and 73.23 with Lamine Yamal (11.79 PPG) as 2x captain.
- Continuous LP relaxation ceiling is 73.23 PPG, giving a 0.01% integrality gap (from unrounded values) across 4 fractional LP variables.
- Club counts stay within the 4-player cap, with at most 2 players per club (Barcelona, Villarreal, Real Betis, and Espanyol at 2 each; 6 clubs at 1 each).

- optimize_laliga_442.py: Cleans the input workbook, maps wingers to FWD, solves the 4-4-2 MILP and LP relaxation, prints the audit, and exports the squad.
- data/laliga_2526.xlsx: Static 2025-26 FútbolFantasy and FBref player input workbook.
- data/optimal_laliga_442.xlsx: Exported 14-player 4-4-2 squad workbook.
- requirements.txt: Required Python packages.

Run: python optimize_laliga_442.py (after running pip install -r requirements.txt)