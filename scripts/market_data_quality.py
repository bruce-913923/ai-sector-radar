"""Fail-closed freshness checks; no regime calculation or generated-state writes."""
from datetime import date, datetime, time, timedelta
from math import isclose
from zoneinfo import ZoneInfo
import requests
from update_data import (fetch_twse_benchmark_rows, normalize_market_date, ohlcv_errors,
                         replay_benchmark_rows, replay_market_date, row_diagnostic, validate_replay_date)

CALENDAR_URL = "https://openapi.twse.com.tw/v1/holidaySchedule/holidaySchedule"


def expected_date(today, official_dates, calendar):
    dates = sorted(d for d in official_dates if d <= today.isoformat())
    if today.isoformat() in dates:
        return today.isoformat()
    if not dates:
        raise ValueError("Official TWSE trading history unavailable; cannot verify freshness")
    entries = {}
    for item in calendar or []:
        day = normalize_market_date(item.get("Date"))
        if day:
            entries.setdefault(day, []).append(str(item.get("Name", "")) + " " + str(item.get("Description", "")))
    if not any(d.startswith(str(today.year) + "-") for d in entries):
        raise ValueError("Official holiday calendar missing requested year; cannot assume holiday")
    cursor = today
    for _ in range(40):
        day = cursor.isoformat()
        if cursor.year != today.year:
            raise ValueError("Prior-year calendar required; refusing to guess across year boundary")
        descriptions = entries.get(day, [])
        closed = any(any(word in text for word in ("放假", "補假", "休市", "無交易")) for text in descriptions)
        explicitly_open = any("開始交易" in text or "最後交易" in text for text in descriptions)
        if descriptions and not closed and not explicitly_open:
            raise ValueError("Unrecognized official calendar entry for " + day)
        if not closed and (cursor.weekday() < 5 or explicitly_open):
            if day not in dates:
                raise ValueError("Expected trading date " + day + " absent from official index history; publication pending or closure unverified")
            return day
        cursor -= timedelta(days=1)
    raise ValueError("No verified recent trading date")


def verify(config, history, rotation, target):
    if history.get("market_date") != target or rotation.get("updated_at") != target:
        raise ValueError("Generated dates do not match expected official trading date " + target)
    configured = {str(stock["ticker"]) for sector in config["sectors"] for stock in sector.get("stocks", [])}
    missing, invalid, details = [], [], []
    for ticker in sorted(configured):
        rows = (history.get("stocks", {}).get(ticker) or {}).get("rows") or []
        matches = [row for row in rows if row.get("date") == target]
        if len(matches) != 1:
            missing.append(ticker)
            continue
        row = matches[0]
        reasons = ohlcv_errors(row)
        if reasons:
            invalid.append(ticker)
            details.append(row_diagnostic(ticker, row, reasons))
    if missing or invalid:
        raise ValueError("Per-stock validation failed: missing_or_duplicate=" + ",".join(missing) + "; invalid_ohlcv=" + ",".join(sorted(set(invalid))) + "; details=" + " | ".join(details))
    return {"expected_market_date": target, "configured_stocks": len(configured), "fresh_stocks": len(configured)}


def verify_current(config, history, rotation):
    now = datetime.now(ZoneInfo("Asia/Taipei"))
    today = now.date()
    replay = replay_market_date(today)
    official_rows = replay_benchmark_rows(replay) if replay else fetch_twse_benchmark_rows()
    official_dates = {row["date"] for row in official_rows}
    if replay:
        validate_replay_date(replay, official_dates)
        result = verify(config, history, rotation, replay)
        print("official dated replay and per-stock checks:", result)
        return result
    target_today = today.isoformat()
    if target_today not in official_dates and now.time() >= time(13, 30):
        # Independent official RWD endpoint; same-day close only after the cash session.
        # Its failure must not turn a weekday into a holiday or accept cached data.
        try:
            alternate_rows = replay_benchmark_rows(target_today)
        except (ValueError, requests.RequestException) as exc:
            print("warning: official RWD closing check unavailable:", exc)
        else:
            official = next((r for r in alternate_rows if r.get("date") == target_today), None)
            if official is not None:
                rows = (history.get("benchmark") or {}).get("rows") or []
                last = rows[-1] if rows else {}
                if last.get("date") != target_today or any(
                    last.get(key) is None or official.get(key) is None
                    or not isclose(last[key], official[key], rel_tol=0, abs_tol=0.005)
                    for key in ("open", "high", "low", "close")
                ):
                    raise ValueError("Generated benchmark OHLC does not match official TWSE RWD closing row")
                official_dates.add(target_today)
    calendar = []
    if today.isoformat() not in official_dates:
        response = requests.get(CALENDAR_URL, timeout=20)
        response.raise_for_status()
        calendar = response.json()
        if not isinstance(calendar, list):
            raise ValueError("Unexpected official holiday calendar schema")
    target = expected_date(today, official_dates, calendar)
    result = verify(config, history, rotation, target)
    print("official freshness and per-stock checks:", result)
    return result
