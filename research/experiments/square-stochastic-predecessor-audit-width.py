"""Exact UAI check by membership cells; run with Python 3.11+ and assertions on."""

from fractions import Fraction
from itertools import product
from math import comb


def interval(r, x):
    # Invert by enumerating the number of unaudited positives.
    possible = []
    for total in range(x, x + 7 - r):
        weights = [comb(total, k) * comb(6 - total, r - k) for k in range(r + 1)]
        if min(sum(weights[:x + 1]), sum(weights[x:])) * 16 > sum(weights):
            possible.append(total)
    assert possible == list(range(min(possible), max(possible) + 1))
    return min(possible), max(possible)


def check(overlap):
    # Cells: common, first only, second only, outside. All permutations
    # within a cell preserve the procedure and the audit law.
    cells = (overlap, 6 - overlap, 6 - overlap, overlap)
    counts = list(product(*(range(size + 1) for size in cells)))
    best = [0, 0]
    max_errors = [Fraction(0)] * 4
    for labels in counts:
        truth = [labels[0] + labels[i] for i in (1, 2)]
        risk = [0, 0]
        draws = 0
        errors = {}
        for sample in counts:
            if sum(sample) != 3:
                continue
            ways = [[comb(p, k) * comb(n - p, r - k) for k in range(r + 1)]
                    for n, p, r in zip(cells, labels, sample)]
            for x in product(*(range(r + 1) for r in sample)):
                weight = 1
                for w, k in zip(ways, x):
                    weight *= w[k]
                if not weight:
                    continue
                draws += weight
                # Exact projection: intersect both constraints on the
                # number of remaining shared positives, allowing all
                # possible unaudited exclusive counts independently.
                lo, hi = 0, overlap - sample[0]
                original, offsets = [], []
                for i in (1, 2):
                    observed = x[0] + x[i]
                    capacity = cells[i] - sample[i]
                    left, right = interval(sample[0] + sample[i], observed)
                    original.append((left, right))
                    offsets.append((observed, observed + capacity))
                    lo = max(lo, left - observed - capacity)
                    hi = min(hi, right - observed)
                assert lo <= hi  # no fallback in either design
                joint = [(max(a, lo + u), min(b, hi + v))
                         for (a, b), (u, v) in zip(original, offsets)]
                events = []
                for j, box in enumerate((original, joint)):
                    risk[j] += weight * sum(b - a for a, b in box)
                    events.append(all(a <= t <= b for t, (a, b) in zip(truth, box)))
                assert events[0] == events[1]
                for i, (t, (a, b)) in enumerate(zip(truth, joint), 1):
                    r = sample[0] + sample[i]
                    for side, wrong in enumerate((t < a, t > b)):
                        key = i, r, side
                        errors[key] = errors.get(key, 0) + weight * wrong
        assert draws == comb(12, 3)
        for (_, r, _), error in errors.items():
            prob = Fraction(error, comb(6, r) * comb(6, 3 - r))
            assert prob <= Fraction(1, 16)
            max_errors[r] = max(max_errors[r], prob)
        best = list(map(max, best, risk))
    risks = [Fraction(v, 6 * comb(12, 3)) for v in best]
    print(overlap, best, risks, risks[0] - risks[1], max_errors)
    assert best == [1976, 1974 if overlap else 1976]


if __name__ == '__main__':
    check(5)
    check(0)
