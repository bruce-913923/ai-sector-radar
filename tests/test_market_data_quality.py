import sys
from pathlib import Path
from datetime import date, datetime
from unittest.mock import patch
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from market_data_quality import expected_date, verify, verify_current

CALENDAR = [
    {"Date":"1150102","Name":"國曆新年開始交易日","Description":"國曆新年開始交易。"},
    {"Date":"1151009","Name":"國慶日","Description":"補假。"},
    {"Date":"1150212","Name":"市場無交易，僅辦理結算交割作業","Description":""},
]


class QualityTests(unittest.TestCase):
    def test_actual_today_overrides_calendar_uncertainty(self):
        self.assertEqual(expected_date(date(2026,10,2), {"2026-10-02"}, []), "2026-10-02")

    def test_missing_weekday_is_not_assumed_holiday(self):
        with self.assertRaisesRegex(ValueError, "publication pending"):
            expected_date(date(2026,10,2), {"2026-10-01"}, CALENDAR)

    def test_weekend_uses_verified_friday(self):
        self.assertEqual(expected_date(date(2026,10,3), {"2026-10-02"}, CALENDAR), "2026-10-02")

    def test_holiday_uses_prior_trading_day(self):
        self.assertEqual(expected_date(date(2026,10,9), {"2026-10-08"}, CALENDAR), "2026-10-08")

    def test_informational_open_day_not_holiday(self):
        with self.assertRaises(ValueError):
            expected_date(date(2026,1,2), {"2025-12-31"}, CALENDAR)

    def test_calendar_outage_not_holiday(self):
        with self.assertRaisesRegex(ValueError, "calendar missing"):
            expected_date(date(2026,10,3), {"2026-10-02"}, [])

    def test_stale_friday_not_accepted_on_weekend(self):
        with self.assertRaises(ValueError):
            expected_date(date(2026,10,3), {"2026-10-01"}, CALENDAR)

    def test_settlement_only_is_not_trading(self):
        self.assertEqual(expected_date(date(2026,2,12), {"2026-02-11"}, CALENDAR), "2026-02-11")

    def test_every_configured_stock_must_have_valid_current_row(self):
        config = {"sectors":[{"stocks":[{"ticker":"1"},{"ticker":"2"}]}]}
        row = {"date":"2026-10-02","open":10,"high":11,"low":9,"close":10,"volume":0}
        history = {"market_date":"2026-10-02","stocks":{"1":{"rows":[row]},"2":{"rows":[dict(row)]}}}
        rotation = {"updated_at":"2026-10-02"}
        self.assertEqual(verify(config,history,rotation,"2026-10-02")["fresh_stocks"],2)
        history["stocks"]["2"]["rows"]=[]
        with self.assertRaisesRegex(ValueError,"missing_or_duplicate=2"):
            verify(config,history,rotation,"2026-10-02")
        history["stocks"]["2"]["rows"]=[dict(row, high=5)]
        with self.assertRaisesRegex(ValueError,"invalid_ohlcv=2"):
            verify(config,history,rotation,"2026-10-02")

    def check_rwd(self, hour=15, official_change=None, no_official_close=False,
                  no_stock=False, today_in_primary=False):
        target = "2026-12-08"
        row = {"date":target, "open":38663.35, "high":39253.95, "low":38243.98,
               "close":38976.81, "volume":0}
        history = {"market_date":target, "benchmark":{"rows":[row]},
                   "stocks":{"2330":{"rows":[] if no_stock else [row]}}}
        with patch("market_data_quality.datetime") as dt, \
             patch("market_data_quality.replay_market_date", return_value=None), \
             patch("market_data_quality.fetch_twse_benchmark_rows",
                   return_value=[row] if today_in_primary else [{"date":"2026-12-07"}]), \
             patch("market_data_quality.replay_benchmark_rows") as alternate, \
             patch("market_data_quality.requests.get") as calendar:
            dt.now.return_value = datetime(2026,12,8,hour)
            calendar.return_value.json.return_value = [{"Date":"1160101","Name":"假日"}]
            alternate.return_value = [dict(row, **(official_change or {}))]
            if no_official_close:
                alternate.side_effect = ValueError("exact date missing")
            if hour < 13 or no_official_close:
                with self.assertRaisesRegex(ValueError,"calendar missing"):
                    verify_current({"sectors":[]},history,{"updated_at":target})
                if hour < 13:
                    alternate.assert_not_called()
                return
            config = {"sectors":[{"stocks":[{"ticker":"2330"}]}]}
            if official_change or no_stock:
                msg = "benchmark OHLC does not match" if official_change else "missing_or_duplicate=2330"
                with self.assertRaisesRegex(ValueError,msg):
                    verify_current(config,history,{"updated_at":target})
            else:
                self.assertEqual(verify_current(config,history,{"updated_at":target}),
                                 {"expected_market_date":target, "configured_stocks":1, "fresh_stocks":1})
            calendar.assert_not_called()
            if today_in_primary:
                alternate.assert_not_called()
            else:
                alternate.assert_called_once_with(target)

    def test_rwd_post_close_validates_after_primary_timeout(self):
        self.check_rwd()

    def test_rwd_does_not_use_same_day_pre_close(self):
        self.check_rwd(hour=11)

    def test_rwd_outage_still_fails_closed(self):
        self.check_rwd(no_official_close=True)

    def test_rwd_rejects_benchmark_mismatch(self):
        self.check_rwd(official_change={"close":38900})

    def test_rwd_preserves_stock_coverage_gate(self):
        self.check_rwd(no_stock=True)

    def test_rwd_fallback_not_used_if_primary_has_official_close(self):
        self.check_rwd(today_in_primary=True)

    def test_uniformly_stale_outputs_fail(self):
        with self.assertRaisesRegex(ValueError,"expected official"):
            verify({"sectors":[]},{"market_date":"2026-10-01"},{"updated_at":"2026-10-01"},"2026-10-02")


if __name__ == "__main__":
    unittest.main()
