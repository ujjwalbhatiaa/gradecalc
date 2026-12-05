import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import pytest
from gradecalc import weighted_grade, needed_on_final, summary

ROWS = [
    {"item": "a1", "weight": 20, "score": 18, "max": 20},
    {"item": "mid", "weight": 30, "score": 60, "max": 100},
]


def test_weighted():
    assert weighted_grade(ROWS) == pytest.approx((20 * 0.9 + 30 * 0.6) / 50 * 100)


def test_needed_on_final():
    assert needed_on_final(ROWS, 50, 80) == pytest.approx((80 - 36) / 50 * 100)


def test_bad_weights():
    with pytest.raises(ValueError):
        needed_on_final(ROWS, 10, 80)


def test_summary():
    assert summary(ROWS)["count"] == 2
