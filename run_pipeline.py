#!/usr/bin/env python3
"""Run the data pipeline to collect and process job data."""

from __future__ import annotations

import sys
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parent
    sys.path.insert(0, str(root))

    from utils.config import load_config
    from utils.logger import setup_logger
    from app.data_pipeline import DataPipeline

    setup_logger()
    config = load_config()
    pipeline = DataPipeline(config)

    print("Loading data pipeline...")
    df = pipeline.load_data()
    print(f"Data loaded: {len(df)} jobs")

    kpi = pipeline.get_kpi_summary()
    for key, val in kpi.items():
        print(f"  {key.replace('_', ' ').title()}: {val}")


if __name__ == "__main__":
    main()
