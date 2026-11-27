# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from typing import Dict

from insider_radar.importers.common import normalize


def parse_row(row: Dict[str, str]):
    return normalize("BSE", row)
