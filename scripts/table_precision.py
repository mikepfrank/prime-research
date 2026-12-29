"""Round each certified ordinate to a dyadic cell, then rerun the decoder.

No use of narrower enclosures in decisions. The exponent j=0 denotes a
zero weight. Runs stop at the first ambiguity, without guessing.
"""
import argparse
import csv
from pathlib import Path

import flint
from flint import arb, ctx

from recover_table import AmbiguousStep, decode, spectrum, verify


def cells(zeros, bits, height):
    step = arb(2)**(-bits)
    coarse = []
    budget = 2 + arb.const_euler() - (4*arb.pi()).log()
    for g in zeros:
        index = int((g/step).floor().unique_fmpz())
        mid = (2*index+1)*step/2
        cell = mid + arb(0, step/2)
        if not (cell.contains(g) and cell > (coarse[-1] if coarse else 0) and cell < height):
            raise ArithmeticError("Dyadic enclosure check failed")
        coarse.append(cell)
        budget -= 2/(cell*cell + arb(1)/4)
    return coarse, budget*(1+arb(1)/height**2)


def run():
    ctx.prec = 832
    T, w = 200, 176
    full, _ = spectrum(T)
    print(f"python-flint {flint.__version__}, {ctx.prec} working bits, "
          f"{len(full)} positive zeros, T={T}, omega={w}")
    print("fraction bits | last unique | first ambiguous | possible exponents")
    data = []
    for bits in [32, 48, 64, 96, 128, 192, 256, 320, 384, 448, 512, 576, 640, 672, 704, 720, 736, 768, 800]:
        zeros, mass = cells(full, bits, T)
        try:
            rows = decode(500, T, w, zeros, mass)
            n, hits = None, []
        except AmbiguousStep as exc:
            rows, n, hits = exc.completed, exc.n, exc.hits
        verify(rows)
        end = len(rows)+1
        if n is not None and n != end+1:
            raise ArithmeticError("Non-consecutive results")
        print(f"{bits:13} | {end:11} | {str(n or '-'):>15} | {hits or '-'}", flush=True)
        data.append((bits,end,n," ".join(map(str,hits))))
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path)
    path = parser.parse_args().csv
    result = run()
    if path:
        with path.open("w",newline="",encoding="utf-8") as file:
            out = csv.writer(file, lineterminator="\n")
            out.writerow(["fraction_bits","last_unique","first_ambiguous","possible_exponents"])
            out.writerows(result)
