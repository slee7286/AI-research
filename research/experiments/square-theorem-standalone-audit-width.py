"""Exact check of the two size-eight audits. No model calls, randomness or files.

Cells in order: only A, shared, only B, neither. Within each cell, permutations
preserve the record rule and audit law. The unobserved truth outside both
groups does not affect either rule, so fix those labels to zero and count all
assignments to them when reporting multiplicities.
"""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import comb, prod


@cache
def interval(r: int, x: int) -> tuple[int, int]:
    keep = []
    for t in range(x, x + 8 - r + 1):
        weights = [comb(t, y) * comb(8 - t, r - y) for y in range(r + 1)]
        if 40 * min(sum(weights[:x+1]), sum(weights[x:])) > comb(8, r):
            keep.append(t)
    assert keep and keep == list(range(keep[0], keep[-1] + 1))
    return keep[0], keep[-1]


Cells = tuple[int, int, int, int]
Bounds = tuple[tuple[int, int], tuple[int, int]]


@cache
def hulls(sizes: Cells, draw: Cells, hits: Cells) -> tuple[Bounds, Bounds]:
    u, v, w, _ = (n - r for n, r in zip(sizes, draw, strict=True))
    a, b = hits[0] + hits[1], hits[1] + hits[2]
    low, high = interval(draw[0] + draw[1], a)
    left, right = interval(draw[1] + draw[2], b)
    separate = ((low, high), (left, right))
    # The two exclusive cells can be filled independently for each feasible
    # number of positives among the remaining shared labels.
    first = max(0, low - a - u, left - b - w)
    last = min(v, high - a, right - b)
    if first > last:
        return separate, separate
    joint = ((max(low, a + first), min(high, a + last + u)),
             (max(left, b + first), min(right, b + last + w)))
    return separate, joint


def check(sizes: Cells) -> None:
    den = comb(16, 3)
    draws = [r for r in product(*(range(min(3, n) + 1) for n in sizes)) if sum(r) == 3]
    rates = [Fraction(0) for _ in range(4)]
    rows = []
    for truth in product(*(range(n + 1) for n in sizes[:3]), (0,)):
        multiplicity = (1 << sizes[3]) * prod(comb(n, t) for n, t in zip(sizes, truth, strict=True))
        totals = truth[0] + truth[1], truth[1] + truth[2]
        widths = [0, 0]
        count = misses = saved = 0
        errors: Counter[tuple[int, int, bool]] = Counter()
        for draw in draws:
            sample = draw[0] + draw[1], draw[1] + draw[2]
            for hits in product(*(range(r + 1) for r in draw)):
                ways = prod(comb(t, x) * comb(n - t, r - x)
                            for n, t, r, x in zip(sizes, truth, draw, hits, strict=True))
                if not ways:
                    continue
                count += ways
                sep, joint = hulls(sizes, draw, hits)
                success = []
                for idx, box in enumerate((sep, joint)):
                    widths[idx] += ways * sum(h - l for l, h in box)
                    success.append(all(l <= t <= h for (l, h), t in zip(box, totals, strict=True)))
                assert success[0] == success[1]
                misses += ways * (not success[0])
                saved += ways * (success[0] and sep != joint)
                for idx, ((l, h), t, r) in enumerate(zip(joint, totals, sample, strict=True)):
                    assert sep[idx][0] <= l <= h <= sep[idx][1]
                    if t < l or t > h:
                        errors[idx, r, t < l] += ways
        assert count == den and 10 * misses <= den
        for (_, r, _), bad in errors.items():
            rates[r] = max(rates[r], Fraction(bad, comb(8, r) * comb(8, 3-r)))
        rows.append((widths, totals, misses, saved, multiplicity))
    assert sum(row[-1] for row in rows) == 2**16 and max(rates) <= Fraction(1, 40)
    for idx in (0, 1):
        maximum = max(row[0][idx] for row in rows)
        winners = 0
        for widths, totals, misses, saved, number in rows:
            assert (widths[idx] == maximum) == (totals == (4, 4))
            if widths[idx] == maximum:
                winners += number
                assert misses == 0 and saved == (6 if sizes[1] else 0)
            if not sizes[1]:
                assert widths[0] == widths[1]
        assert winners == (8960 if sizes[1] else 4900)
        assert maximum == (7258 if idx and sizes[1] else 7264)
        print(sizes, ("separate", "joint")[idx], Fraction(maximum, 8 * den), winners)
    print("Largest projected side errors by own sample size:", *rates)


if __name__ == "__main__":
    check((1, 7, 1, 7))
    check((8, 0, 8, 0))
