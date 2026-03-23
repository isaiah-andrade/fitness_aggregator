from datetime import date
from .models import DailyMetrics
from .parsers import parse_mfp_logs, parse_apple_watch_logs
import time

class AggregatorEngine:
    def __init__(self, mfp_dir: str, watch_dir: str):
        self.mfp_dir = mfp_dir
        self.watch_dir = watch_dir

        self.file_read_count = 0
        self._source_last_updated = time.time()

    def simulate_file_change(self):
        self._source_last_updated = time.time()

    # calculates net deficit for a specific date
    def get_daily_metrics(self, target_date: date) -> DailyMetrics:
        self.file_read_count += 1

        diet_data = parse_mfp_logs(self.mfp_dir)
        activity_data = parse_apple_watch_logs(self.watch_dir)

        cal_in = diet_data.get(target_date, 0)
        cal_out = activity_data.get(target_date, 0)

        return DailyMetrics(
            target_date=target_date,
            calories_in=cal_in,
            calories_out=cal_out,
            net_deficit=cal_out - cal_in
        )
