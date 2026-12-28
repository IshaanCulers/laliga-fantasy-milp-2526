import numpy as np
import pandas as pd
from scipy.optimize import milp, LinearConstraint, Bounds

BUDGET, SQUAD_SIZE, MAX_PER_CLUB = 100.0, 14, 4
FORMATION = {"GK": 1, "DEF": 4, "MID": 4, "FWD": 2}
WINGERS = ["Lamine Yamal", "Vinicius Júnior", "Nicolas Pépé", "Marcus Rashford"]

# 1. Load, clean, and normalize winger positions
df = pd.read_excel("data/laliga_2526.xlsx")
req_cols = ["Player", "Position", "Team", "Value_M", "Total_Points", "Games_Played"]
df = df.dropna(subset=req_cols).reset_index(drop=True)
if df.empty:
    raise ValueError("Input dataset is empty after dropping missing rows.")

df.loc[df["Player"].isin(WINGERS), "Position"] = "FWD"
df["PPG"] = df["Total_Points"] / df["Games_Played"].replace(0, 1)

n = len(df)
ppg, val = df["PPG"].to_numpy(float), df["Value_M"].to_numpy(float)
I, Z, ones, zeros = np.eye(n), np.zeros((n, n)), np.ones(n), np.zeros(n)

# 2. Decision vector: [x (14-man squad), y (Starting XI), c (2x captain)]
c_obj = np.r_[zeros, -ppg, -ppg]
rules = [
    LinearConstraint(np.r_[ones, zeros, zeros], SQUAD_SIZE, SQUAD_SIZE),  # 14 in squad
    LinearConstraint(np.r_[zeros, ones, zeros], 11, 11),                  # 11 starters
    LinearConstraint(np.r_[zeros, zeros, ones], 1, 1),                    # 1 captain
    LinearConstraint(np.r_[val, zeros, zeros], 0, BUDGET),                # total cost <= 100M
    LinearConstraint(np.hstack([-I, I, Z]), -np.inf, 0),                  # starter <= squad
    LinearConstraint(np.hstack([Z, -I, I]), -np.inf, 0),                  # captain <= starter
]
for pos, k in FORMATION.items():
    mask = (df["Position"] == pos).to_numpy(float)
    rules.append(LinearConstraint(np.r_[zeros, mask, zeros], k, k))
for team in df["Team"].unique():
    mask = (df["Team"] == team).to_numpy(float)
    rules.append(LinearConstraint(np.r_[mask, zeros, zeros], 0, MAX_PER_CLUB))

# 3. Solve MILP and continuous LP relaxation
res = milp(c=c_obj, integrality=np.ones(3 * n), bounds=Bounds(0, 1), constraints=rules)
if not res.success or res.x is None:
    raise RuntimeError(f"MILP failed: {res.message}")
lp = milp(c=c_obj, integrality=np.zeros(3 * n), bounds=Bounds(0, 1), constraints=rules)

# 4. Extract, export, and audit
x, y, c = np.round(res.x).astype(int).reshape(3, n)
squad = df[x == 1].copy()
squad["Role"] = np.where(c[x == 1] == 1, "Captain (2x)", np.where(y[x == 1] == 1, "Starter", "Bench"))
role_ord = {"Captain (2x)": 0, "Starter": 1, "Bench": 2}
pos_ord = {"GK": 0, "DEF": 1, "MID": 2, "FWD": 3}
squad = squad.sort_values(
    by=["Role", "Position"],
    key=lambda col: col.map(role_ord if col.name == "Role" else pos_ord),
)[["Role", "Position", "Player", "Team", "Value_M", "PPG"]].round(2)

squad.to_excel("data/optimal_laliga_442.xlsx", index=False)
print(squad.to_string(index=False))

xi = squad[squad["Role"] != "Bench"]
cap = squad[squad["Role"] == "Captain (2x)"].iloc[0]
spent, xi_spent = float(val @ x), float(val @ y)
raw_ppg, milp_obj = float(ppg @ y), -res.fun
lp_obj = -lp.fun if lp.success else float("nan")
gap = max(0.0, (lp_obj - milp_obj) / lp_obj * 100) if lp.success and lp_obj > 0 else float("nan")
frac = int(np.sum((lp.x > 1e-6) & (lp.x < 1 - 1e-6))) if lp.success else -1

print("\n=== CONSTRAINT & SOLVER AUDIT ===")
print(f"Budget: EUR {spent:.2f}M / {BUDGET:.2f}M (XI: {xi_spent:.2f}M, Bench: {spent - xi_spent:.2f}M, Slack: {BUDGET - spent:.2f}M)")
print(f"Squad: {int(x.sum())}/{SQUAD_SIZE} | Starters: {int(y.sum())}/11 | Pos: {xi['Position'].value_counts().to_dict()}")
print(f"Clubs (max {MAX_PER_CLUB}): {squad['Team'].value_counts().to_dict()}")
print(f"Captain (2x): {cap['Player']} ({float(ppg @ c):.2f} PPG)")
print(f"XI PPG: {raw_ppg:.2f} raw | {milp_obj:.2f} w/ 2x Cap | LP Ceiling: {lp_obj:.2f} | Gap: {gap:.2f}% | LP Frac Vars: {frac}")
