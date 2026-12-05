"""gradecalc: weighted course grade calculator for CSV gradebooks."""
import argparse
import csv
import statistics
import sys


def load(path):
    rows = []
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            rows.append({"item": r["item"], "weight": float(r["weight"]),
                         "score": float(r["score"]), "max": float(r["max"])})
    return rows


def weighted_grade(rows):
    """Return the weighted percentage across all rows."""
    total_w = sum(r["weight"] for r in rows)
    if total_w <= 0:
        raise ValueError("weights must sum to a positive number")
    return sum(r["weight"] * r["score"] / r["max"] for r in rows) / total_w * 100


def needed_on_final(rows, final_weight, target):
    """Percent needed on a final worth final_weight to reach target overall."""
    done_w = sum(r["weight"] for r in rows)
    if abs(done_w + final_weight - 100) > 1e-6:
        raise ValueError("weights plus final_weight must equal 100")
    earned = sum(r["weight"] * r["score"] / r["max"] for r in rows)
    return (target - earned) / final_weight * 100


def summary(rows):
    pct = [r["score"] / r["max"] * 100 for r in rows]
    return {"count": len(rows), "mean": statistics.mean(pct),
            "median": statistics.median(pct), "weighted": weighted_grade(rows)}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv")
    p.add_argument("--final-weight", type=float)
    p.add_argument("--target", type=float, default=80.0)
    a = p.parse_args(argv)
    rows = load(a.csv)
    s = summary(rows)
    print(f"items: {s['count']}  mean: {s['mean']:.1f}%  median: {s['median']:.1f}%  weighted: {s['weighted']:.1f}%")
    if a.final_weight is not None:
        print(f"needed on final for {a.target:.0f}%: {needed_on_final(rows, a.final_weight, a.target):.1f}%")
    return 0


if __name__ == "__main__":
    sys.exit(main())
