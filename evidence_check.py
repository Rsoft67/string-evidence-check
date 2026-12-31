"""Which kind of evidence does a high-confidence STRING link rest on?

Input: a "protein.links.detailed" file of the STRING database (one species).
1. Rebuild the combined score from the seven evidence scores, to be sure they are read correctly.
2. Remove one evidence type at a time and see which links fall under the threshold.

Usage: python evidence_check.py 4932.protein.links.detailed.v12.0.txt.gz [threshold]
"""
import sys

import numpy as np
import pandas as pd

CHANNELS = ["neighborhood", "fusion", "cooccurence", "coexpression", "experimental", "database", "textmining"]
PRIOR = 0.041  # chance that two random proteins are linked, as documented by STRING


def combined(scores):
    """Combine scores (0 to 1000) as STRING documents it: take the prior out, combine, put it back once."""
    s = np.clip((np.asarray(scores, float) / 1000 - PRIOR) / (1 - PRIOR), 0, None)
    total = 1 - np.prod(1 - s, axis=1)
    return np.floor((total + PRIOR * (1 - total)) * 1000 + 1e-9).astype(int)


def load(path):
    d = pd.read_csv(path, sep=" ")
    return d[d.protein1 < d.protein2].reset_index(drop=True)  # each pair is written twice


def needed(links, threshold=700):
    """For the links at or above the threshold: which evidence types can the link not lose?"""
    high = links[links.combined_score >= threshold].copy()
    m = high[CHANNELS].to_numpy(float)
    for i, name in enumerate(CHANNELS):
        without = m.copy()
        without[:, i] = 0
        high["needs_" + name] = combined(without) < threshold
    return high


def report(path, threshold=700):
    links = load(path)
    gap = np.abs(combined(links[CHANNELS]) - links.combined_score)
    print(f"{len(links):,} pairs, rebuilt score within {gap.max()} of 1000, exact for {100 * (gap == 0).mean():.1f} %")
    high = needed(links, threshold)
    flags = high[["needs_" + c for c in CHANNELS]]
    print(f"{len(high):,} links at {threshold} or more")
    for c in CHANNELS:
        print(f"  fall under {threshold} without {c:13} {100 * high['needs_' + c].mean():5.1f} %")
    print(f"  cannot lose at least one evidence type  {100 * flags.any(axis=1).mean():5.1f} %")
    return high


if __name__ == "__main__":
    report(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 700)
