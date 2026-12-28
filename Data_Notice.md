Data Notice

This repository is a static, non-commercial portfolio project that demonstrates mixed-integer linear programming for fantasy squad selection.

- Sources: The input workbook (data/laliga_2526.xlsx) is a static 2025-26 season snapshot pulled in December 2026 combining fantasy points from FútbolFantasy and basic player statistics from FBref. The Value_M column is a synthetic cost proxy for budget-constrained modeling, not an official transfer or market valuation.
- Scope: The workbooks (data/laliga_2526.xlsx and data/optimal_laliga_442.xlsx) contain only publicly reported player names, clubs, positions, synthetic price proxies, and basic season point totals or per-game averages. They do not contain player photos, club logos, injury or medical records, biometric or tracking data, contract details, or contact information.
- Affiliation: This project is not affiliated with, endorsed by, or sponsored by LaLiga, FútbolFantasy, FBref, Sports Reference, FIFPRO, or any football club. Underlying rights remain with their respective owners.
- Use: The snapshot is included only so the optimization script runs offline for educational inspection. No license is granted over third-party source data, and the dataset is not intended for commercial use or further redistribution.
- Code license: Any repository license file (such as MIT) covers only the Python script (optimize_laliga_442.py) and does not cover the Excel files in data/.
- Corrections and removal: If you are a player, representative, or rights holder and would like any data corrected or removed, please open an issue in this repository so the relevant records or files can be reviewed and removed.