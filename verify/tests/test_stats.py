"""Exact McNemar test used for 'harmful' comparisons against the baseline (gate_v2.py)."""
from math import comb

import pytest

from gate_v2 import mcnemar_exact


def binom_two_sided(b, c):
    n, k = b + c, min(b, c)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) * 0.5 ** n)


@pytest.mark.parametrize("b, c", [(0, 0), (1, 0), (5, 5), (38, 6), (44, 9), (10, 3), (0, 12)])
def test_matches_binomial_definition(b, c):
    assert mcnemar_exact(b, c) == pytest.approx(binom_two_sided(b, c))


def test_symmetric_and_bounded():
    for b, c in [(3, 9), (20, 1)]:
        assert mcnemar_exact(b, c) == mcnemar_exact(c, b)
        assert 0 <= mcnemar_exact(b, c) <= 1


def test_reported_values():
    assert mcnemar_exact(38, 6) < 0.001      # UC3 vs baseline, first 150
    assert mcnemar_exact(44, 9) < 0.001      # UC4 vs baseline, first 150
    assert mcnemar_exact(0, 0) == 1.0


def test_against_scipy_if_installed():
    stats = pytest.importorskip("scipy.stats")
    for b, c in [(38, 6), (12, 7), (3, 0)]:
        assert mcnemar_exact(b, c) == pytest.approx(stats.binomtest(min(b, c), b + c, 0.5).pvalue)
