#!/usr/bin/env python3
"""
Simple Timebot placeholder script — adds Python to the repository.
This script prints the current UTC time and can be extended into a bot.
"""
from datetime import datetime


def get_utc_now_iso():
    """Return current UTC time as ISO8601 string."""
    return datetime.utcnow().replace(microsecond=0).isoformat() + "Z"


def main():
    print("Timebot (Python) — current UTC time:", get_utc_now_iso())


if __name__ == "__main__":
    main()
