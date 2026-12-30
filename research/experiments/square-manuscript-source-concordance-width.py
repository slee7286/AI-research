"""Exact one-truth certificates against a 1% width improvement, not a grid of joint maxima.

For each design maximize one separate coordinate by counting draws. Realize
that same total in both groups. Enumerate compatible allocations of missing
shared positives at this one truth and bound the joint maximum from below.
"""
from fractions import Fraction
from itertools import product
from math import comb


def interval(h: int, r: int, x: int) -> tuple[int, int]:
    """Feasible unaudited positives surviving both strict tests."""
    keep = []
    for t in range(x, x + h - r + 1):
        mass = [comb(t, i) * comb(h - t, r - i) for i in range(r + 1)]
        if 80 * min(sum(mass[:x + 1]), sum(mass[x:])) > comb(h, r):
            keep.append(t - x)
    assert keep and keep == list(range(keep[0], keep[-1] + 1))
    return keep[0], keep[-1]


def samples(k: int, t: int) -> list[tuple[int, int, int]]:
    return [(x + y, x, comb(t, x) * comb(k - t, y))
            for x in range(t + 1) for y in range(k - t + 1)]


def check(h: int) -> dict[int, Fraction]:
    k = h // 2
    bounds = {(r, x): interval(h, r, x) for r in range(h + 1) for x in range(r + 1)}
    result = {}
    for b in range(3, h + 1):
        def marginal(t: int) -> int:
            return sum(w * comb(h, b - r) * (bounds[r, x][1] - bounds[r, x][0])
                       for r, x, w in samples(h, t) if r <= b)

        t = max(range(h + 1), key=marginal)
        shared = samples(k, t // 2)
        exclusive = samples(k, t - t // 2)
        draws = separate = joint = 0
        for (a, x, u), (s, y, v), (d, z, w) in product(exclusive, shared, exclusive):
            if not 0 <= b - a - s - d <= k:
                continue
            count = u * v * w * comb(k, b - a - s - d)
            draws += count
            la, ha = bounds[a + s, x + y]
            lb, hb = bounds[d + s, z + y]
            width = ha - la + hb - lb
            separate += count * width
            # With j shared positives remaining, the two exclusive fills are independent.
            js = [j for j in range(k - s + 1)
                  if max(la, j) <= min(ha, j + k - a) and max(lb, j) <= min(hb, j + k - d)]
            if js:
                width = (min(ha, js[-1] + k - a) - max(la, js[0])
                         + min(hb, js[-1] + k - d) - max(lb, js[0]))
            joint += count * width
        assert draws == comb(2 * h, b) and separate == 2 * marginal(t)
        assert 99 * separate < 100 * joint <= 100 * separate
        result[b] = Fraction(separate - joint, separate)
    return result


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O: assertions verify the certificate.')
    gaps = {(h, b): gap for h in range(8, 25, 2) for b, gap in check(h).items()}
    print(len(gaps), max(gaps, key=lambda design: gaps[design]), max(gaps.values()))
