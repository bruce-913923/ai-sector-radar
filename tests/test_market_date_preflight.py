import sys
from pathlib import Path
from datetime import datetime
from unittest.mock import patch
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from market_date_preflight import should_generate
from test_market_data_quality import CALENDAR_2026, CALENDAR_2027
from requests import RequestException


class MarketDatePreflightTests(unittest.TestCase):
    def exercise(self, now, target, rows, calendar=None, *, replay=None, missing=False):
        row = {"date": target, "open": 10, "high": 11, "low": 9, "close": 10, "volume": 1}
        history = {"market_date": target, "benchmark": {"rows": [dict(row)]},
                   "stocks": {"2330": {"rows": [] if missing else [dict(row)]}}}
        config = {"sectors": [{"stocks": [{"ticker": "2330"}]}]}
        with patch("market_date_preflight.replay_market_date", return_value=replay), \
             patch("market_date_preflight.calendar_for_year", return_value=calendar) as cal, \
             patch("market_data_quality.calendar_for_year", return_value=calendar), \
             patch("market_date_preflight.fetch_twse_benchmark_rows",
                   return_value=[dict(row, date=d) for d in rows]) as official, \
             patch("market_date_preflight.replay_benchmark_rows",
                   side_effect=ValueError("exact day missing")):
            if calendar is None and not replay and now.hour >= 14:
                cal.side_effect = RequestException("dated source down")
            result = should_generate(now, config, history, {"updated_at": target})
            return result, cal, official

    def test_known_christmas_holiday_skips_before_state_generation(self):
        result, _, _ = self.exercise(datetime(2026,12,25,14,10), "2026-12-24",
                                     ["2026-12-24"], CALENDAR_2026)
        self.assertFalse(result)

    def test_new_year_cross_boundary_skips(self):
        result, _, _ = self.exercise(datetime(2027,1,1,14,10), "2026-12-31",
                                     ["2026-12-31"], CALENDAR_2027)
        self.assertFalse(result)

    def test_late_schedule_before_cash_close_skips_no_fake_today(self):
        result, cal, _ = self.exercise(datetime(2026,12,29,0,24), "2026-12-28",
                                       ["2026-12-28", "2026-12-29"], CALENDAR_2026)
        self.assertFalse(result)
        cal.assert_not_called()

    def test_delayed_run_with_stale_previous_day_fails(self):
        with self.assertRaisesRegex(ValueError, "2026-12-28"):
            self.exercise(datetime(2026,12,29,0,24), "2026-12-24",
                          ["2026-12-28"], CALENDAR_2026)

    def test_holiday_does_not_skip_if_coverage_missing(self):
        with self.assertRaisesRegex(ValueError, "missing_or_duplicate=2330"):
            self.exercise(datetime(2026,12,25,14,10), "2026-12-24",
                          ["2026-12-24"], CALENDAR_2026, missing=True)

    def test_actual_close_overrides_scheduled_closure(self):
        result, _, _ = self.exercise(datetime(2027,1,1,14,10), "2026-12-31",
                                     ["2026-12-31", "2027-01-01"], CALENDAR_2027)
        self.assertTrue(result)

    def test_open_day_and_spring_last_day_run_normal_validation(self):
        for d in (datetime(2027,1,4,14,10), datetime(2027,2,1,14,10)):
            result, _, official = self.exercise(d, "2026-12-31", [], CALENDAR_2027)
            self.assertTrue(result)
            official.assert_not_called()

    def test_settlement_only_day_skips(self):
        result, _, _ = self.exercise(datetime(2027,2,3,14,10), "2027-02-01",
                                     ["2027-02-01"], CALENDAR_2027)
        self.assertFalse(result)

    def test_unknown_calendar_is_not_holiday(self):
        result, _, _ = self.exercise(datetime(2026,12,30,14,10), "2026-12-29", ["2026-12-30"])
        self.assertTrue(result)
        with self.assertRaisesRegex(ValueError, "Calendar and current official close unavailable"):
            self.exercise(datetime(2026,12,30,14,10), "2026-12-29", ["2026-12-29"])

    def test_explicit_dated_replay_not_prevented(self):
        result, cal, official = self.exercise(datetime(2027,1,1,0,24), "2026-12-31", [],
                                              replay="2026-12-31")
        self.assertTrue(result)
        cal.assert_not_called()
        official.assert_not_called()


if __name__ == "__main__":
    unittest.main()
