#!/usr/bin/env python3
"""Fuzzy string matching with multiple algorithms."""
import argparse
def levenshtein(a, b):
    m, n = len(a), len(b); d = list(range(n+1))
    for i in range(1, m+1):
        prev, d[0] = d[0], i
        for j in range(1, n+1):
            cost = 0 if a[i-1] == b[j-1] else 1
            prev, d[j] = d[j], min(d[j]+1, d[j-1]+1, prev+cost)
    return d[n]
def ratio(a, b):
    d = levenshtein(a, b); return 1 - d / max(len(a), len(b), 1)
def main():
    p = argparse.ArgumentParser(); p.add_argument("query"); p.add_argument("candidates", nargs="+")
    p.add_argument("-t", "--threshold", type=float, default=0.0)
    a = p.parse_args()
    results = [(c, ratio(a.query.lower(), c.lower())) for c in a.candidates]
    for c, r in sorted(results, key=lambda x: -x[1]):
        if r >= a.threshold: print(f"{r:.2f}  {c}")
if __name__ == "__main__": main()
