"""Six-port support, permutation traces and crossings. Python 3.10+, standard library.

From the repository root run python3 verification/sectors.py. All numbers used
in comparisons are integers or rational numbers. A word lists occupied ports
with repetition, so 001245 has two photons in port 0.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations
from math import comb, factorial, prod

PORTS = range(6)
PERMS = tuple(permutations(PORTS))
FULL = tuple(combinations_with_replacement(PORTS, 6))
# Twice the real part and 2/sqrt(3) times the imaginary part of omega**j.
RE = (2, 1, -1, -2, -1, 1)
IM = (0, 1, 1, 0, -1, -1)


def check(actual, expected):
    if actual != expected:
        raise AssertionError((actual, expected))


def cycle_type(p):
    lengths, seen = [], set()
    for i in PORTS:
        length = 0
        while i not in seen:
            seen.add(i)
            length += 1
            i = p[i]
        if length:
            lengths.append(length)
    return tuple(sorted(lengths, reverse=True))


def character(shape, cycles):
    """Frobenius coefficient of x**(shape+delta) in Vandermonde times power sums."""
    n = len(shape)
    poly = Counter({(0,) * n: 1})
    for r in cycles:
        new = Counter()
        for exps, count in poly.items():
            for i in range(n):
                y = list(exps)
                y[i] += r
                new[tuple(y)] += count
        poly = new
    result = 0
    for p in permutations(range(n)):
        sign = (-1) ** sum(x > y for i, x in enumerate(p) for y in p[i+1:])
        result += sign * poly[tuple(shape[i] - i + p[i] for i in range(n))]
    return result


def orbit(s):
    return {tuple(sorted((int(r) + j) % 6 for r in s)) for j in PORTS}


def fragments(y, k):
    # Repeated subwords represent distinct choices of surviving slots.
    return combinations(y, k)


def forbidden(full_bright):
    holes = orbit("001245") | orbit("001335")
    check(len(full_bright), 68)
    dark = {}
    for k in range(7):
        bright = {z for y in full_bright for z in fragments(y, k)}
        dark[k] = set(combinations_with_replacement(PORTS, k)) - bright
    check([len(dark[k]) for k in range(7)], [0, 0, 0, 0, 6, 54, 394])
    check(dark[6], {y for y in FULL if sum(y) % 6} | holes)
    check(dark[5], {z for y in holes for z in fragments(y, 5)})
    check(dark[4], orbit("0124"))
    return dark


def trace_weights():
    """Pair the two assignments by a relative permutation g on input labels.

    For fixed g the phase differences are permutations of j-g(j) mod 6.
    Regroup by that multiset and by cycle type, preserving all 720**2 terms.
    """
    classes = Counter(map(cycle_type, PERMS))
    shapes = sorted(classes, reverse=True)
    chi = {s: {c: character(s, c) for c in shapes} for s in shapes}
    for s in shapes:
        for t in shapes:
            check(sum(classes[c] * chi[s][c] * chi[t][c] for c in shapes),
                  720 * int(s == t))

    groups = defaultdict(Counter)
    for g in PERMS:
        diff = tuple(sorted((j - g[j]) % 6 for j in PORTS))
        groups[diff][cycle_type(g)] += 1

    # Translating all outputs adds a multiple of 6 to each phase difference.
    # Cache one sum per orbit. Retain the factorial for repeated differences.
    sums = {}
    for d in groups:
        words = set(permutations(d))
        copies = 720 // len(words)
        for y in FULL:
            if (d, y) in sums:
                continue
            phases = Counter(sum(a*b for a, b in zip(y, w)) % 6 for w in words)
            re = copies * sum(RE[i]*v for i, v in phases.items())
            im = copies * sum(IM[i]*v for i, v in phases.items())
            for j in PORTS:
                z = tuple(sorted((r+j) % 6 for r in y))
                sums[d, z] = (re, im)

    answer = {}
    for s in shapes:
        weights = {d: sum(n * chi[s][c] for c, n in counts.items())
                   for d, counts in groups.items()}
        denom = 2 * 6**6 * chi[s][(1,)*6]
        row = {}
        for y in FULL:
            check(sum(w*sums[d, y][1] for d, w in weights.items()), 0)
            re = sum(w*sums[d, y][0] for d, w in weights.items())
            mult = prod(factorial(v) for v in Counter(y).values())
            row[y] = F(re, denom * mult)
        check(sum(row.values()), 1)
        check(min(row.values()) >= 0, True)
        answer["".join(map(str, s))] = row
    return answer


EXPECTED = """
6      0      0      0      0
51     4/5    22/15  1      0.623295
42     10/9   50/27  68/81  0.562788
411    7/5    32/15  13/15  0.5957388
33     6/5    28/15  13/15  0.5786802
321    3/2    7/3    11/12  0.63477675
3111   11/5   3      9/10   0.6698781
222    8/5    14/5   4/5    0.6009876
2211   20/9   10/3   26/27  0.723168
21111  18/5   22/5   1      0.8148762
111111 6      6      1      0.925101
"""


def quadratic(row):
    a, b, c = row
    return a, b-2*a, a-b+c


def crossings(table):
    a, b, c = (table[s] for s in ("51", "42", "222"))
    for s, row in table.items():
        if s != "6":
            check(all(5*x >= 4*y for x, y in zip(row, a)), True)
        if s not in ("6", "51", "222"):
            check(all(x >= y for x, y in zip(row, b)), True)
    check(tuple(405*(x-y) for x, y in zip(quadratic(a), quadratic(b))),
          (-126, 96, 95))
    check(tuple(405*(x-y) for x, y in zip(quadratic(b), quadratic(c))),
          (-198, 12, 202))
    check(tuple(405*x for x in quadratic(b)), (450, -150, 40))
    for func, lo, hi in [
        (lambda p: 95*p**2+96*p-126, "0.75235", "0.75236"),
        (lambda p: 101*p**2+6*p-99, "0.96079", "0.96080"),
        (lambda p: 40*p**4-150*p**3+450*p**2-243, "0.8295831061", "0.8295831062"),
    ]:
        check(func(F(lo)) < 0 < func(F(hi)), True)


def main():
    rows = trace_weights()
    null = rows["6"]
    dark = forbidden({y for y in FULL if null[y]})
    # Negative control: the full charge test on five survivors has false alarms.
    check(sum(w*sum(sum(z) % 6 != 0 for z in fragments(y, 5))
              for y, w in null.items()) / 6, F(5, 6))

    p = F(9, 10)
    table, rates = {}, {}
    for s, row in rows.items():
        table[s] = tuple(sum(w*sum(z in dark[k] for z in fragments(y, k))
                             for y, w in row.items()) for k in (4, 5, 6))
        rates[s] = sum(v*p**k*(1-p)**(6-k) for k, v in enumerate(table[s], 4))
    expected = {}
    for line in EXPECTED.strip().splitlines():
        s, *values = line.split()
        expected[s] = tuple(map(F, values))
    check({s: row+(rates[s],) for s, row in table.items()}, expected)
    check(tuple(x/comb(6, k) for k, x in enumerate(table["42"], 4)),
          (F(2, 27), F(25, 81), F(68, 81)))
    check(min((rates[s], s) for s in rows if s != "6"), (F(140697, 250000), "42"))
    check(min(table[s][2]*p**6 for s in rows if s != "6"), F("0.4251528"))
    check(rates["51"] * F(5, 6), F("0.5194125"))
    crossings(table)
    print("shape  c4     c5     c6     flag at 0.9")
    print(EXPECTED.strip())
    print("Exact support, traces, controls and crossover brackets passed.")


if __name__ == "__main__":
    main()
