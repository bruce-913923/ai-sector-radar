"""Fail-closed freshness checks; no regime calculation or generated-state writes."""
from datetime import date, datetime, time, timedelta
from math import isclose
from zoneinfo import ZoneInfo
import requests
from update_data import (fetch_twse_benchmark_rows, normalize_market_date, ohlcv_errors,
                         replay_benchmark_rows, replay_market_date, row_diagnostic, validate_replay_date)

CALENDAR_URL = "https://openapi.twse.com.tw/v1/holidaySchedule/holidaySchedule"
DATED_CALENDAR_URL = "https://www.twse.com.tw/rwd/zh/holidaySchedule/holidaySchedule"
CASH_CLOSE = time(13, 30)


class MissingCalendarYear(ValueError):
    def __init__(self, year):
        self.year = year
        super().__init__(f"Official holiday calendar missing requested year {year}; cannot assume holiday")


def calendar_for_year(year):
    """The OpenAPI calendar rolls forward; request and validate the actual year."""
    def validated(entries):
        if not isinstance(entries, list) or not entries:
            raise MissingCalendarYear(year)
        for item in entries:
            day = normalize_market_date(item.get("Date")) if isinstance(item, dict) else None
            if not day or date.fromisoformat(day).year != year:
                raise MissingCalendarYear(year)
            if not all(isinstance(item.get(key), str) for key in ("Name", "Description")):
                raise ValueError("Unexpected official holiday calendar row")
        return entries

    try:
        response = requests.get(DATED_CALENDAR_URL,
                                params={"date": str(year), "response": "json"}, timeout=20)
        response.raise_for_status()
        payload = response.json()
        if (not isinstance(payload, dict) or payload.get("stat") != "ok"
                or normalize_market_date(payload.get("date")) != f"{year}-01-01"
                or payload.get("title") != f"{year - 1911} 年市場開休市日期"
                or payload.get("fields") != ["日期", "名稱", "說明"]
                or not isinstance(payload.get("data"), list)):
            raise MissingCalendarYear(year)
        entries = []
        for row in payload["data"]:
            if not isinstance(row, list) or len(row) != 3:
                raise ValueError("Unexpected official dated holiday calendar row")
            entries.append(dict(zip(("Date", "Name", "Description"), row)))
        return validated(entries)
    except (ValueError, requests.RequestException) as exc:
        print("warning: dated official holiday calendar unavailable:", exc)
    # The live OpenAPI list is usable only if its actual dates match this year.
    response = requests.get(CALENDAR_URL, timeout=20)
    response.raise_for_status()
    return validated(response.json())


def calendar_day(day, calendar):
    """Classify one date, never treat a description of future days as today's closure."""
    calendar = calendar or []
    key = day.isoformat()
    entries = [item for item in calendar if normalize_market_date(item.get("Date")) == key]
    if not any((normalize_market_date(item.get("Date")) or "").startswith(str(day.year) + "-")
               for item in calendar):
        raise MissingCalendarYear(day.year)
    states = set()
    for item in entries:
        name = str(item.get("Name", ""))
        description = str(item.get("Description", ""))
        opened = any(word in name for word in ("開始交易", "最後交易"))
        closed_in_name = any(word in name for word in ("放假", "補假", "休市", "無交易"))
        if opened and closed_in_name:
            raise ValueError("Conflicting official calendar entry for " + key)
        if opened:
            # E.g. 2027-02-01 is the last trading day; Description mentions
            # that 2/2 and 2/3 have no trading. Those dates have their own rows.
            states.add("open")
        elif closed_in_name or any(word in description for word in ("放假", "補假", "休市", "無交易")):
            states.add("closed")
        else:
            raise ValueError("Unrecognized official calendar entry for " + key)
    if len(states) > 1:
        raise ValueError("Conflicting official calendar entries for " + key)
    if states:
        return states.pop()
    return "open" if day.weekday() < 5 else "closed"


def expected_date(today, official_dates, calendar):
    dates = {d for d in official_dates if d <= today.isoformat()}
    if today.isoformat() in dates:
        return today.isoformat()
    if not dates:
        raise ValueError("Official TWSE trading history unavailable; cannot verify freshness")
    cursor = today
    for _ in range(40):
        day = cursor.isoformat()
        # A real dated close proves this session, including across a year boundary.
        # It is reached only after every intervening date was proven closed.
        if day in dates:
            return day
        if calendar_day(cursor, calendar) == "open":
            raise ValueError("Expected trading date " + day + " absent from official index history; publication pending or closure unverified")
        cursor -= timedelta(days=1)
    raise ValueError("No verified recent trading date")


def resolve_expected_date(today, official_dates, calendar=None):
    if today.isoformat() in official_dates:
        return today.isoformat()
    if not official_dates:
        raise ValueError("Official TWSE trading history unavailable; cannot verify freshness")
    entries = list(calendar) if calendar is not None else calendar_for_year(today.year)
    try:
        return expected_date(today, official_dates, entries)
    except MissingCalendarYear as exc:
        if exc.year != today.year - 1:
            raise
        return expected_date(today, official_dates, entries + calendar_for_year(exc.year))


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
    if now.time() < CASH_CLOSE and target_today in official_dates:
        raise ValueError("Cannot validate same-day close before cash close")
    target = resolve_expected_date(today, official_dates)
    result = verify(config, history, rotation, target)
    print("official freshness and per-stock checks:", result)
    return result
