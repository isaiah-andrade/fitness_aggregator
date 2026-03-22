from datetime import date
from typing import Dict

def parse_mfp_logs(directory_path: str) -> Dict[date, int]:
    return {
        date(2026, 3, 1): 2200,
        date(2026, 3, 2): 2500,
        date(2026, 3, 3): 2100,
    }

def parse_apple_watch_logs(directory_path: str) -> Dict[date, int]:
    return {
        date(2026, 3, 1): 2800,
        date(2026, 3, 2): 2600,
        date(2026, 3, 3): 3000,
    }