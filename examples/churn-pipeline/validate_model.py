"""
validate_model.py — Block a new model from being promoted if it regresses
against the current production model. Meant to run in CI.

Usage:
    python validate_model.py --new-accuracy 0.85 --production-accuracy 0.84
"""
import argparse
import sys


def validate_new_model(new_accuracy: float, production_accuracy: float, min_improvement: float = -0.01) -> bool:
    """Reject the new model if it regresses accuracy by more than 1%."""
    delta = new_accuracy - production_accuracy
    if delta < min_improvement:
        raise ValueError(
            f"New model regresses accuracy by {abs(delta):.2%} "
            f"(new: {new_accuracy:.4f}, production: {production_accuracy:.4f}) — rejected."
        )
    print(f"New model accepted. Delta vs. production: {delta:+.2%}")
    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--new-accuracy", type=float, required=True)
    parser.add_argument("--production-accuracy", type=float, required=True)
    args = parser.parse_args()

    try:
        validate_new_model(args.new_accuracy, args.production_accuracy)
    except ValueError as e:
        print(f"VALIDATION FAILED: {e}")
        sys.exit(1)
