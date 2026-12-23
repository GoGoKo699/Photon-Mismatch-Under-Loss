"""Exact finite checks for photon mismatch under loss. Python 3.10+, no dependencies.

Run with python3 verification/verify.py from the repository root. The optical
calculation propagates the entire input and thins the output, independently of
the input-loss and kernel arguments. Finite checks do not prove uniform bounds.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, prod


def check(actual, expected, label):
    if actual != expected:
        raise AssertionError(f"{label}: got {actual!r}, expected {expected!r}")


# An amplitude (a, b) denotes a + b*z with z = exp(i*pi/3), z^2 = z - 1.
# A whole matrix shares a denominator sqrt(d), applied after squaring.
ROOTS = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))


def norm2(pair):
    a, b = pair
    return a * a + a * b + b * b


def add_count(record, i):
    return record[:i] + (record[i] + 1,) + record[i + 1:]


def propagate(matrix, d, tag):
    """Return integer numerators of full count probabilities over d**n."""
    n = len(matrix[0])
    amplitudes = {(0,) * len(matrix): (1, 0)}
    for j in range(n):
        if j == tag:
            continue
        # Multiply the output creation polynomial by input j's linear form.
        new = defaultdict(lambda: (0, 0))
        for counts, (a, b) in amplitudes.items():
            for i, row in enumerate(matrix):
                c, e = row[j]
                out = add_count(counts, i)
                x, y = new[out]
                new[out] = (x + a*c - b*e, y + a*e + b*c + b*e)
        amplitudes = new

    weights = defaultdict(int)
    for counts, amplitude in amplitudes.items():
        # Only the matching photons contribute occupation factorials.
        w = norm2(amplitude) * prod(factorial(k) for k in counts)
        if tag is None:
            weights[counts] += w
        else:
            for i, row in enumerate(matrix):
                weights[add_count(counts, i)] += w * norm2(row[tag])
    check(sum(weights.values()), d**n, f"full normalization, tag={tag}")
    return weights


def thin(weights, n, denominator):
    """Remove the common p**k (1-p)**(n-k) from every size-k probability."""
    totals = [0] * (n + 1)
    partial = defaultdict(int)
    for full, w in weights.items():
        if w:
            for y in product(*(range(b + 1) for b in full)):
                term = w * prod(comb(b, r) for b, r in zip(full, y))
                partial[y] += term
                totals[sum(y)] += term
    check(totals, [comb(n, k) * denominator for k in range(n + 1)],
          "normalization at each detected size")
    return partial


def dark_records(matrix, d):
    n = len(matrix[0])
    null = thin(propagate(matrix, d, None), n, d**n)
    tagged = defaultdict(int)
    for j in range(n):
        for y, w in propagate(matrix, d, j).items():
            tagged[y] += w
    denominator = n * d**n
    one = thin(tagged, n, denominator)
    return {y: F(w, denominator) for y, w in one.items() if not null.get(y)}


def coefficients(records, n):
    coeff = [F(0)] * (n + 1)
    for y, w in records.items():
        coeff[sum(y)] += w
    return coeff


def check_orbits(records):
    # Compare every partial record individually, including completeness of
    # each orbit and equality of all its members' exact weights.
    expected = [
        ("0124", 6, F(1, 9)),
        ("00124", 12, F(7, 324)),
        ("00125", 12, F(1, 36)),
        ("00133", 12, F(1, 54)),
        ("00135", 6, F(7, 324)),
        ("00234", 6, F(7, 324)),
        ("01234", 6, F(2, 81)),
    ]
    partial = {y: w for y, w in records.items() if sum(y) < 6}
    for representative, size, weight in expected:
        orbit = set()
        for sign, shift in product((-1, 1), range(6)):
            labels = [(sign * int(i) + shift) % 6 for i in representative]
            orbit.add(tuple(labels.count(i) for i in range(6)))
        check(len(orbit), size, f"orbit size for {representative}")
        for y in orbit:
            check(partial.pop(y, None), weight, f"orbit member {y}")
        print(f"  {representative:5}  {size:2} records at {weight} each")
    check(partial, {}, "unlisted partial dark records with positive tag weight")


def check_optics():
    print("Coefficients of p^k (1-p)^(n-k), starting at k=0")
    expected = {
        2: [0, 0, F(1, 2)],
        3: [0, 0, 0, F(2, 3)],
        6: [0, 0, 0, 0, F(2, 3), F(11, 9), F(5, 6)],
    }
    for n in (2, 3, 6):
        matrix = [[ROOTS[i*j*(6//n) % 6] for j in range(n)] for i in range(n)]
        records = dark_records(matrix, n)
        coeff = coefficients(records, n)
        check(coeff, expected[n], f"F{n} coefficients")
        print(f"F{n}:", *coeff)
        if n == 6:
            check_orbits(records)
            p = F(9, 10)
            power = sum(w*p**k*(1-p)**(6-k) for k, w in enumerate(coeff))
            check(power, F(41553, 80000), "F6 power at 0.9")
            print(f"F6 at p=0.9: {power} ({float(power):.7f})")

    pairs = [[((-1)**(i*j), 0) if i//2 == j//2 else (0, 0)
              for j in range(6)] for i in range(6)]
    coeff = coefficients(dark_records(pairs, 2), 6)
    check(coeff, [0, 0] + [F(comb(4, i), 2) for i in range(5)], "three pairs")
    print("Three balanced pairs:", *coeff)

    splitter = [[(3, 0), (4, 0)], [(4, 0), (-3, 0)]]
    check(dark_records(splitter, 25), {}, "3:4 splitter dark records")
    check(propagate(splitter, 25, None)[(1, 1)], 49, "3:4 null coincidence")
    print("3:4 splitter: null coincidence 49/625, dark power 0 at p=1")


def check_walk(limit=128):
    # The pair (a,b) here means a + b*sqrt(2). At p0 = 2 - sqrt(2),
    # an up step multiplies by p0 and a down step by sqrt(2) - 1.
    # Compute L_s directly, then check the one- and two-step recurrences.
    walk = {0: (1, 0)}
    predictions = {0: (1, 0)}
    for s in range(limit + 1):
        check((sum(a for a, b in walk.values()), sum(b for a, b in walk.values())),
              (1, 0), f"walk normalization at s={s}")
        loss = tuple(sum(max(1-x, 0)*ab[i] for x, ab in walk.items())
                     for i in (0, 1))
        check(loss, predictions.pop(s), f"walk recurrence at s={s}")
        check(loss == (1, 0), s in (0, 2, 4), f"critical ties at s={s}")
        if s % 2 == 0:
            # Compare the next two direct values to the predicted changes
            # -mu*Pr(S_s <= 0) and -2*mu*Pr(S_s <= -4), mu=3-2*sqrt(2).
            for steps, cutoff in ((1, 0), (2, -4)):
                a, b = (sum(ab[i] for x, ab in walk.items() if x <= cutoff)
                        for i in (0, 1))
                u, v = loss
                predictions[s+steps] = (u - steps*(3*a - 4*b), v - steps*(3*b - 2*a))

        new = defaultdict(lambda: (0, 0))
        for x, (a, b) in walk.items():
            u, v = new[x+1]
            new[x+1] = (u + 2*a - 2*b, v + 2*b - a)
            u, v = new[x-1]
            new[x-1] = (u - a + 2*b, v - b + a)
        walk = new
    print(f"Critical walk through s={limit}: L_s=1 only at s=0, 2, 4")


def kernel_trace(v, t):
    """Compute tr(W P_ker) by exact elimination in the subset basis."""
    s = len(v)
    columns = list(combinations(range(s), t))
    rows = list(combinations(range(s), t+1))
    # These examples have more columns than rows. L has full row rank.
    # Solve (L L^T) X = L so that P_ker = I - L^T X.
    matrix = [[sum(v[i] for i in set(r) - set(c)) if set(c) <= set(r) else 0
               for c in columns] for r in rows]
    augmented = []
    for r in matrix:
        gram_row = [sum(a*b for a, b in zip(r, other)) for other in matrix]
        augmented.append(list(map(F, gram_row + r)))
    for i in range(len(rows)):
        # Positive definiteness gives a pivot in each leading principal block.
        pivot = augmented[i][i]
        augmented[i] = [x/pivot for x in augmented[i]]
        for j, row in enumerate(augmented):
            if j != i:
                augmented[j] = [x - row[i]*y for x, y in zip(row, augmented[i])]
    diag = [1 - sum(r[j]*a[len(rows)+j] for r, a in zip(matrix, augmented))
            for j in range(len(columns))]
    check(sum(diag), len(columns) - len(rows), f"kernel dimension at {s}, {t}")
    mass = sum(x*x for x in v)
    return sum(d * F(sum(x*x for i, x in enumerate(v) if i not in c), mass)
               for d, c in zip(diag, columns))


def check_kernels():
    for v, t in [((3, 4), 1), ((1, 2, 3), 2), ((1, 2, 3, 4), 2),
                 ((1, 1, 2, 2, 3), 3), ((1, 1, 1, 2, 2, 2), 3)]:
        s = len(v)
        bound = F(s-t, s) * (comb(s, t) - comb(s, t+1))
        check(kernel_trace((1,)*s, t), bound, "flat kernel trace")
        trace = kernel_trace(v, t)
        check(trace < bound, True, f"strict trace comparison for {v}, t={t}")
        if s == 2:
            check(trace, F(288, 625), "3:4 kernel trace")
        print(f"Kernel v={v}, t={t}: {trace} < {bound} (flat)")


if __name__ == "__main__":
    check_optics()
    check_walk()
    check_kernels()
    print("All exact checks passed.")
