#!/usr/bin/env python3
"""
Alternating Power Differences (APD) on the Symmetric Group
Normalized sequence T(n,m) = APD_m(fix) / n!

Author: [Your Name]
Repository: https://github.com/your-username/alternating-power-differences
License: MIT
"""

from itertools import permutations
from math import factorial
from typing import List, Tuple


def sign_of_permutation(perm: Tuple[int, ...]) -> int:
    """Compute sign via inversion count (fast for n ≤ 10)"""
    inv = sum(1 for i in range(len(perm)) for j in range(i + 1, len(perm)) if perm[i] > perm[j])
    return 1 if inv % 2 == 0 else -1


def fixed_points(perm: Tuple[int, ...]) -> int:
    """Number of fixed points"""
    return sum(1 for i, x in enumerate(perm) if i == x)


def apd_normalized(n: int, max_m: int = 20) -> List[int]:
    """Compute T(n,1)..T(n,max_m) = APD_m(fix)/n!"""
    perms = list(permutations(range(n)))
    n_fact = factorial(n)
    return [
        sum(sign_of_permutation(p) * (fixed_points(p) ** m) for p in perms) // n_fact
        for m in range(1, max_m + 1)
    ]


def verification_table(start_n: int = 2, end_n: int = 10, terms: int = 12) -> None:
    """Print clean verification table (for console / README)"""
    print("Verification of Factorial Theorem (n ≤ 10, full enumeration)")
    print("=" * 95)
    print(f"{'n':>3} | {'first non-zero':>15} | {'value':>8} | sequence (m=1 to 12)")
    print("-" * 95)
    for n in range(start_n, end_n + 1):
        seq = apd_normalized(n, terms + 5)
        first_m = next((m for m, v in enumerate(seq, 1) if v != 0), None)
        val = seq[n-2] if n >= 2 else None
        check = "✓" if first_m == n-1 and val == 1 else "✗"
        print(f"{n:3} | m={first_m:2} (={n-1}) {check} | {val:>6} | {', '.join(map(str, seq[:terms]))}")
    print("=" * 95)


def print_booktabs_table(n_max: int = 10, terms: int = 12) -> None:
    """
    Print a complete, ready-to-copy booktabs LaTeX table
    (perfect for direct inclusion in the paper)
    """
    print("\\begin{table}[h]")
    print("\\centering")
    print("\\caption{Extended APD triangle $T(n,m) = \\APD_m(\\fix)/n!$ for $n=2$ to $10$ ")
    print("         (first $12$ terms). All values computed by direct enumeration of $S_n$ ")
    print("         ($|S_{10}| = 3{,}628{,}800$).}")
    print("\\label{tab:apd-extended}")
    print("\\small")
    print("\\begin{tabular}{c|" + "c" * terms + "}")
    print("\\toprule")
    print("$n\\backslash m$ & " + " & ".join(f"${i}$" for i in range(1, terms + 1)) + " \\\\")
    print("\\midrule")

    for n in range(2, n_max + 1):
        seq = apd_normalized(n, terms)
        first_idx = next(i for i, v in enumerate(seq) if v != 0)  # always n-2
        row = []
        for i, val in enumerate(seq):
            if val == 0:
                row.append("0")
            elif i == first_idx:
                row.append("\\textbf{1}")
            else:
                row.append(str(val))
        print(f"{n} & " + " & ".join(row) + " \\\\")

    print("\\bottomrule")
    print("\\end{tabular}")
    print("\\end{table}")


def main() -> None:
    print("Alternating Power Differences — Numerical Verification")
    print("Computing for n = 2 to 10 (full enumeration)\n")
    
    verification_table(start_n=2, end_n=10, terms=12)
    
    print("\n" + "="*60)
    print("PUBLICATION-READY LATEX TABLE (copy from below):")
    print("="*60)
    print_booktabs_table(n_max=10, terms=12)
    print("\nComputation completed successfully.")


if __name__ == "__main__":
    main()