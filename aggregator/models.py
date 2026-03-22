# Copyright 2026 Isaiah Andrade
from dataclasses import dataclass
from datetime import date

@dataclass
class DailyMetrics:
    target_date: date
    calories_in: int
    calories_out: int
    net_deficit: int
