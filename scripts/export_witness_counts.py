"""Enclose all 57 singleton scores for the offline subset explorer.

Run with --write to regenerate cells.json. The default checks the saved
intervals against a fresh evaluation. Requires python-flint==0.9.0.
"""

import argparse
import json
from math import isqrt
from pathlib import Path

from flint import arb, ctx

from check_pole_spectrum import LO, X, Y, mobius, spectral_table

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT/"research"/"note-06"/"cells.json"
SCALE = 10**12


def enc(x):
    v = x*SCALE
    a = int(v.lower().floor().unique_fmpz())
    b = int(v.upper().ceil().unique_fmpz())
    if a > b or not (v >= a and v <= b):
        raise ArithmeticError("Outward rounding failed")
    return [a, b]


def generate():
    logs, zero, pole, trivial, errors = spectral_table()
    raw = {n: zero[n]+pole[n]+trivial[n]+arb(0, errors[n].upper()) for n in logs}
    # Each input weight v_m multiplies sum_{a^j=m} mu(j)*Lambda(a).
    corr = {n: arb(0) for n in logs}
    for a in logs:
        j, n = 1, a
        while n <= X:
            corr[n] += mobius(j)*raw[a]
            n, j = n*a, j+1
    cells = []
    for n in range(LO, X+1):
        w = (-(1+1/logs[X])*logs[n]).exp()/logs[X]
        cells.append([n, *enc(corr[n]/logs[n]), *enc(corr[n]*w), *enc(raw[n]*w)])
    return {"scale": SCALE, "height": Y, "columns": ["n", "countLo", "countHi",
            "poleLo", "poleHi", "uncorrectedLo", "uncorrectedHi"], "cells": cells}


def verify(cells):
    rows = cells["cells"]
    if [r[0] for r in rows] != list(range(LO, X+1)) or cells["scale"] != SCALE:
        raise ValueError("Index or scale changed")
    width = sum(r[2]-r[1] for r in rows)
    if width >= SCALE or any(r[2] < r[1] for r in rows):
        raise ArithmeticError("No uniform bound below one")
    for j in range(1, 7):
        if sum(abs(row[j]) for row in rows) >= 2**52:
            raise ArithmeticError("Unsafe browser sum")
    answers = []
    for row in rows:
        lo, hi = row[1:3]
        label = hi//SCALE
        if not (lo <= label*SCALE <= hi and label in (0, 1)):
            raise ArithmeticError("Inconsistent cell")
        answers.append(label)
    print("Endpoints use the integer scale", SCALE)
    print("Sum of all 57 count widths:", width, "/", SCALE)
    print("Unique counts for all", 2**len(rows), "subsets by nonnegative widths.")
    print("Prime count on the full interval:", sum(answers))
    # Control only after computing and checking the entire spectral table.
    for n, a in enumerate(answers, LO):
        if a != int(all(n % j for j in range(2, isqrt(n)+1))):
            raise ArithmeticError("Independent count mismatch")
    print("Independent trial-division comparison passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    ctx.prec = 128
    data = generate()
    verify(data)
    if args.write:
        FILE.write_text(json.dumps(data, separators=(",", ":"))+"\n",
                        encoding="ascii", newline="\n")
    elif json.loads(FILE.read_text(encoding="ascii")) != data:
        raise ArithmeticError("Archived decimal cells differ")
