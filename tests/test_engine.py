from datetime import date
from aggregator.engine import AggregatorEngine

def test_basic_deficit_calculations():
    engine = AggregatorEngine("/mock/mfp", "/mock/watch")
    metrics = engine.get_daily_metrics(date(2026, 3, 1))

    assert metrics.calories_in == 2200
    assert metrics.calories_out == 2800
    assert metrics.net_deficit == 600
    assert engine.file_read_count == 1
