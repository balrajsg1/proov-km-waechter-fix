# analyze.py
# Summary: The two obvious breakdown predictors — total mileage and car age — have near-zero
# correlation with actual breakdowns (r ~ 0.002 and r ~ -0.001). What separates cars that
# broke down from those that did not is km_since_service (r = 0.40), avg_daily_km (r = 0.25),
# and load_factor (r = 0.22). A car running hard and overdue for service is the risk profile.

import pandas as pd

# Weights reflect each feature's relative correlation with broke_down.
WEIGHTS: dict[str, float] = {
    "km_since_service": 4.0,
    "avg_daily_km":     2.5,
    "load_factor":      2.2,
}

FEATURES: list[str] = [
    "odometer_km", "km_since_service", "avg_daily_km", "load_factor", "age_years"
]


# ── 1. Load ───────────────────────────────────────────────────────────────────

def load_data(path: str) -> pd.DataFrame:
    """Load the fleet history CSV and return it as a DataFrame."""
    return pd.read_csv(path)


# ── 2. Group comparison ───────────────────────────────────────────────────────

def print_group_comparison(df: pd.DataFrame) -> None:
    """Print per-feature means for the broke-down and intact groups, plus Pearson r."""
    broke    = df[df["broke_down"] == 1]
    no_broke = df[df["broke_down"] == 0]

    print("=" * 72)
    print(f"Fleet history: {len(df)} cars  |  broke down: {len(broke)}  |  did not: {len(no_broke)}")
    print("=" * 72)
    print(f"\n{'Feature':<22} {'Broke mean':>12} {'OK mean':>12} {'D mean':>10}  {'r':>7}")
    print("-" * 68)

    for col in FEATURES:
        bm   = broke[col].mean()
        nm   = no_broke[col].mean()
        diff = bm - nm
        r    = df[col].corr(df["broke_down"])
        flag = "  << signal" if abs(r) >= 0.20 else ""
        print(f"{col:<22} {bm:>12.1f} {nm:>12.1f} {diff:>+10.1f}  {r:>+7.4f}{flag}")

    print()
    print("Key finding: odometer_km and age_years look like the obvious predictors")
    print("but their correlation with breakdowns is essentially zero (r ~ 0.00).")
    print("The real signals are km_since_service, avg_daily_km, and load_factor.")


# ── 3. Risk score ─────────────────────────────────────────────────────────────

def add_risk_scores(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of df with a 'risk_score' column (0-100).

    Each predictive feature is min-max normalised to [0, 1], then combined
    as a weighted average. Weights are proportional to each feature's
    Pearson r with broke_down (4.0 / 2.5 / 2.2 for the three signals).
    """
    out = df.copy()
    total_weight = sum(WEIGHTS.values())

    for col, w in WEIGHTS.items():
        col_min = df[col].min()
        col_max = df[col].max()
        out[f"_norm_{col}"] = (df[col] - col_min) / (col_max - col_min)

    out["risk_score"] = (
        sum(out[f"_norm_{col}"] * w for col, w in WEIGHTS.items())
        / total_weight
        * 100
    ).round(1)

    return out


# ── 4. Ranked table ───────────────────────────────────────────────────────────

def print_ranked_table(df_scored: pd.DataFrame) -> pd.DataFrame:
    """Print all cars ranked by risk score (highest first) and return the ranked frame."""
    cols = ["car_id", "km_since_service", "avg_daily_km", "load_factor",
            "odometer_km", "age_years", "broke_down", "risk_score"]
    ranked = (
        df_scored[cols]
        .sort_values("risk_score", ascending=False)
        .reset_index(drop=True)
    )

    print()
    print("=" * 72)
    print(f"{'Rank':<5} {'Car':<12} {'km_since_svc':>13} {'avg_daily':>10} {'load':>6} "
          f"{'odo_km':>8} {'age':>4} {'broke':>6} {'risk':>6}")
    print("-" * 72)

    for i, row in ranked.iterrows():
        marker = "  *" if row["broke_down"] else ""
        print(
            f"{i + 1:<5} {row['car_id']:<12} {row['km_since_service']:>13,} "
            f"{row['avg_daily_km']:>10,} {row['load_factor']:>6.2f} "
            f"{row['odometer_km']:>8,} {int(row['age_years']):>4} "
            f"{'yes' if row['broke_down'] else 'no':>6} "
            f"{row['risk_score']:>6.1f}{marker}"
        )

    return ranked


# ── 5. Validation summary ─────────────────────────────────────────────────────

def print_validation(ranked: pd.DataFrame) -> None:
    """Print how many actual breakdowns the top-25% of the risk list captures."""
    total_broke  = ranked["broke_down"].sum()
    top_n        = int(len(ranked) * 0.25)
    top_found    = ranked.head(top_n)["broke_down"].sum()
    recall_pct   = 100 * top_found / total_broke

    print()
    print("=" * 72)
    print(f"Validation: top-25% of risk list ({top_n} cars) contains "
          f"{top_found} of {total_broke} cars that actually broke down "
          f"({recall_pct:.0f}% recall).")
    print()
    print("Factors that matter:  km_since_service (r=0.40), avg_daily_km (r=0.25),")
    print("                      load_factor (r=0.22).")
    print("Factors that do NOT:  odometer_km (r=0.00), age_years (r=0.00).")
    print("=" * 72)


# ── Entry point ───────────────────────────────────────────────────────────────

df          = load_data("fleet_history.csv")
print_group_comparison(df)
df_scored   = add_risk_scores(df)
ranked      = print_ranked_table(df_scored)
print_validation(ranked)
