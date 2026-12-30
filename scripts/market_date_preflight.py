#!/usr/bin/env python3
"""Read-only gate for cash-market generation; no strategy or market-data writes."""
import os
from datetime import datetime, timedelta
from math import isclose
from zoneinfo import ZoneInfo

import requests

from market_data_quality import (CASH_CLOSE, calendar_day, calendar_for_year,
                                 resolve_expected_date, verify)
from update_data import (CONFIG_PATH, HISTORY_PATH, ROTATION_PATH,
                         fetch_twse_benchmark_rows, read_json, replay_benchmark_rows,
                         replay_market_date)


def should_generate(now, config, history, rotation):
    """Skip only verified non-trading/pre-close executions whose prior data is complete."""
    today = now.date()
    if replay_market_date(today):
        # The existing exact-date replay performs its own official checks.
        return True

    before_close = now.time() < CASH_CLOSE
    entries = None
    if not before_close:
        try:
            entries = calendar_for_year(today.year)
            if calendar_day(today, entries) == "open":
                return True
        except (ValueError, requests.RequestException) as exc:
            # Unknown is not closed. Proceed only when a dated current close
            # is independently available, including the normal RWD fallback.
            print("Calendar preflight uncertain; checking actual official close:", exc)
            rows = fetch_twse_benchmark_rows()
            if today.isoformat() in {row["date"] for row in rows}:
                return True
            try:
                alternate = replay_benchmark_rows(today.isoformat())
            except (ValueError, requests.RequestException) as close_exc:
                raise ValueError("Calendar and current official close unavailable; refusing generation") from close_exc
            if not any(row["date"] == today.isoformat() for row in alternate):
                raise ValueError("Calendar and current official close unavailable; refusing generation")
            return True

    # A delayed run before today's close may not produce today's cash data.
    # For a calendar-closed day, check for an actual same-day official close first.
    cutoff = today - timedelta(days=1) if before_close else today
    rows = fetch_twse_benchmark_rows()
    actual_dates = {row["date"] for row in rows if row["date"] <= cutoff.isoformat()}
    if not before_close and today.isoformat() in actual_dates:
        return True  # Actual official close overrides scheduled calendar.
    target = resolve_expected_date(cutoff, actual_dates, entries)
    result = verify(config, history, rotation, target)
    benchmark = (history.get("benchmark") or {}).get("rows") or []
    last = benchmark[-1] if benchmark else {}
    official = next(row for row in rows if row["date"] == target)
    if last.get("date") != target or any(
        last.get(key) is None or official.get(key) is None
        or not isclose(last[key], official[key], rel_tol=0, abs_tol=0.005)
        for key in ("open", "high", "low", "close")
    ):
        raise ValueError("Published benchmark does not match expected official prior close " + target)
    print("Skip cash generation; prior official session verified:", result,
          "reason:", "before cash close" if before_close else "calendar closed")
    return False


def main():
    decision = should_generate(datetime.now(ZoneInfo("Asia/Taipei")),
                               read_json(CONFIG_PATH), read_json(HISTORY_PATH),
                               read_json(ROTATION_PATH))
    output = os.environ.get("GITHUB_OUTPUT")
    if not output:
        print("generate=" + str(decision).lower())
        return
    with open(output, "a", encoding="utf-8") as file:
        file.write("generate=" + str(decision).lower() + "\n")


if __name__ == "__main__":
    main()
