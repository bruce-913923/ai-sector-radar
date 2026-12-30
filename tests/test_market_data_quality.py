import sys
from pathlib import Path
from datetime import date, datetime
from unittest.mock import patch
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from market_data_quality import (calendar_for_year, expected_date, resolve_expected_date,
                                 verify, verify_current, DATED_CALENDAR_URL, CALENDAR_URL)

CALENDAR = [
    {"Date":"1150102","Name":"國曆新年開始交易日","Description":"國曆新年開始交易。"},
    {"Date":"1151009","Name":"國慶日","Description":"補假。"},
    {"Date":"1150212","Name":"市場無交易，僅辦理結算交割作業","Description":""},
]


# Recorded from the TWSE dated 115/116 annual-calendar JSON reports. Exact
# holiday/settlement/open-day text matters; these are not invented closure days.
CALENDAR_2026 = [
    {"Date": "2026-12-25", "Name": "行憲紀念日", "Description": "依規定放假1日。"},
]
CALENDAR_2027 = [
    {"Date": "2027-01-01", "Name": "中華民國開國紀念日", "Description": "依規定放假1日。"},
    {"Date": "2027-01-04", "Name": "國曆新年開始交易日", "Description": "國曆新年開始交易。"},
    {"Date": "2027-02-01", "Name": "農曆春節前最後交易日", "Description": "農曆春節前最後交易。<br>2月2日及2月3日市場無交易，僅辦理結算交割作業。"},
    {"Date": "2027-02-02", "Name": "市場無交易，僅辦理結算交割作業。", "Description": ""},
    {"Date": "2027-02-03", "Name": "市場無交易，僅辦理結算交割作業。", "Description": ""},
]

def dated_payload(year, rows):
    return {"stat": "ok", "date": f"{year}0101", "title": f"{year-1911} 年市場開休市日期",
            "fields": ["日期", "名稱", "說明"],
            "data": [[r["Date"], r["Name"], r["Description"]] for r in rows]}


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

    def test_dated_calendar_recovers_2026_when_live_calendar_rolled_forward(self):
        with patch("market_data_quality.requests.get") as get:
            get.return_value.json.return_value = dated_payload(2026, CALENDAR_2026)
            self.assertEqual(resolve_expected_date(date(2026,12,25), {"2026-12-24"}), "2026-12-24")
            get.assert_called_once_with(DATED_CALENDAR_URL,
                                       params={"date": "2026", "response": "json"}, timeout=20)

    def test_wrong_year_calendar_cannot_establish_closure(self):
        with patch("market_data_quality.requests.get") as get:
            get.return_value.json.side_effect = [dated_payload(2027, CALENDAR_2027), CALENDAR_2027]
            with self.assertRaisesRegex(ValueError, "missing requested year 2026"):
                calendar_for_year(2026)

    def test_fallback_openapi_must_match_year(self):
        with patch("market_data_quality.requests.get") as get:
            get.return_value.json.side_effect = [{}, CALENDAR_2027]
            self.assertEqual(calendar_for_year(2027), CALENDAR_2027)
            get.assert_called_with(CALENDAR_URL, timeout=20)

    def test_new_year_holiday_preserves_verified_previous_year_close(self):
        self.assertEqual(expected_date(date(2027,1,1), {"2026-12-31"}, CALENDAR_2027),
                         "2026-12-31")
        self.assertEqual(expected_date(date(2027,1,3), {"2026-12-31"}, CALENDAR_2027),
                         "2026-12-31")

    def test_new_year_without_dec31_does_not_assume_extra_holiday(self):
        with patch("market_data_quality.calendar_for_year", return_value=CALENDAR_2026) as get:
            with self.assertRaisesRegex(ValueError, "2026-12-31 absent"):
                resolve_expected_date(date(2027,1,1), {"2026-12-30"}, CALENDAR_2027)
            get.assert_called_once_with(2026)

    def test_spring_last_trading_day_is_not_closed(self):
        with self.assertRaisesRegex(ValueError, "2027-02-01 absent"):
            expected_date(date(2027,2,1), {"2027-01-29"}, CALENDAR_2027)
        with self.assertRaisesRegex(ValueError, "2027-02-01 absent"):
            expected_date(date(2027,2,2), {"2027-01-29"}, CALENDAR_2027)
        self.assertEqual(expected_date(date(2027,2,3), {"2027-02-01"}, CALENDAR_2027),
                         "2027-02-01")

    def test_future_rows_do_not_make_missing_weekday_valid(self):
        with self.assertRaisesRegex(ValueError, "2027-02-01 absent"):
            expected_date(date(2027,2,2), {"2027-01-29", "2027-02-11"}, CALENDAR_2027)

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

    def test_primary_today_row_before_cash_close_not_accepted(self):
        with patch("market_data_quality.datetime") as dt, \
             patch("market_data_quality.replay_market_date", return_value=None), \
             patch("market_data_quality.fetch_twse_benchmark_rows",
                   return_value=[{"date": "2026-12-08"}]):
            dt.now.return_value = datetime(2026,12,8,11,30)
            with self.assertRaisesRegex(ValueError, "before cash close"):
                verify_current({"sectors": []}, {}, {})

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
