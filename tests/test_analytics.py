import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


def test_align_series_nominal():
    inst = [
        {"date": "2026-01-01", "close": 100.0},
        {"date": "2026-01-02", "close": 110.0},
    ]
    bench = [
        {"date": "2026-01-02", "close": 200.0},
        {"date": "2026-01-03", "close": 210.0},
    ]

    aligned_inst, aligned_bench = align_series(inst, bench)

    assert len(aligned_inst) == 1
    assert aligned_inst[0]["date"] == "2026-01-02"
    assert aligned_bench[0]["close"] == 200.0


def test_calculate_period_return_known_value():
    prices = [
        {"date": "2026-01-01", "close": 100.0},
        {"date": "2026-01-02", "close": 115.0},
    ]

    result = calculate_period_return(prices)

    assert result == pytest.approx(15.0)


def test_calculate_base_100_single_element_edge_case():
    prices = [{"date": "2026-01-01", "ticker": "AAPL", "close": 250.0}]

    result = calculate_base_100(prices)

    assert result == [{"date": "2026-01-01", "ticker": "AAPL", "value": 100.0}]


def test_calculate_relative_performance_zero():
    assert calculate_relative_performance(5.0, 5.0) == pytest.approx(0.0)
