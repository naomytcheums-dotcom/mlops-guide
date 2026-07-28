"""
monitor.py — Check for input feature drift between a reference dataset
(e.g., the training data) and a recent window of live prediction inputs.

Usage:
    python monitor.py --reference data/customers.csv --live data/recent_inputs.csv
"""
import argparse
import pandas as pd
from scipy.stats import ks_2samp

MONITORED_FEATURES = ["tenure_months", "monthly_charges", "total_charges", "support_tickets_last_90d"]


def check_input_drift(reference_df: pd.DataFrame, live_df: pd.DataFrame, features: list, threshold: float = 0.05):
    """Runs a Kolmogorov-Smirnov test per feature. Returns the list of drifted features."""
    drifted = []
    for feature in features:
        _, p_value = ks_2samp(reference_df[feature], live_df[feature])
        if p_value < threshold:
            drifted.append({"feature": feature, "p_value": round(p_value, 4)})
    return drifted


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--reference", required=True, help="Path to reference (training) data CSV")
    parser.add_argument("--live", required=True, help="Path to recent live prediction inputs CSV")
    args = parser.parse_args()

    reference_df = pd.read_csv(args.reference)
    live_df = pd.read_csv(args.live)

    drifted = check_input_drift(reference_df, live_df, MONITORED_FEATURES)

    if drifted:
        print(f"DRIFT DETECTED on {len(drifted)} feature(s):")
        for d in drifted:
            print(f"  - {d['feature']} (p={d['p_value']})")
        print("Consider triggering a retraining pipeline.")
    else:
        print("No significant drift detected.")
