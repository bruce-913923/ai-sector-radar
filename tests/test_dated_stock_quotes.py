"""Exact-date official exchange table regression tests; no live network."""
import copy
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import update_data as m

DATE = "2026-12-29"
TWSE_FIELDS = ["證券代號", "證券名稱", "成交股數", "開盤價", "最高價", "最低價", "收盤價"]
TPEX_FIELDS = ["代號", "名稱", "收盤", "開盤", "最高", "最低", "成交股數"]
TWSE = {"stat": "OK", "date": "20261229", "tables": [
    {"title": "115年12月29日 每日收盤行情(全部(不含權證、牛熊證、可展延牛熊證))",
     "fields": TWSE_FIELDS,
     "data": [["8046", "南電", "12,522,406", "464.5", "498.5", "462.5", "498.5"]]},
]}
TPEX = {"stat": "ok", "date": "20261229", "tables": [
    {"title": "上櫃股票行情", "date": "115/12/29", "fields": TPEX_FIELDS,
     "data": [["8358", "金居", "244", "229", "244", "226.5", "6,983,333"],
              ["3081", "聯亞", "1300", "1280", "1325", "1275", "10,123,456"]]},
    {"title": "管理股票", "fields": TPEX_FIELDS, "data": []},
]}


def row(day=DATE, **overrides):
    return dict(date=day, open=100, high=105, low=95, close=102, volume=500, **overrides)


class DatedStockQuotesTests(unittest.TestCase):
    def test_named_fields_and_exact_shares(self):
        for market, payload, ticker, expected in [
            ("twse", TWSE, "8046", [464.5, 498.5, 462.5, 498.5, 12522406]),
            ("tpex", TPEX, "8358", [229, 244, 226.5, 244, 6983333]),
        ]:
            data = copy.deepcopy(payload)
            table = data["tables"][0]
            table["fields"].reverse()
            for record in table["data"]:
                record.reverse()
            result = m.parse_dated_stock_rows(data, market, DATE, {ticker})
            self.assertEqual(set(result), {ticker})
            record = result[ticker]
            self.assertEqual([record[k] for k in ("open", "high", "low", "close", "volume")], expected)
            self.assertEqual(record["source"], market + "-dated-daily")
            self.assertEqual(record["source_date"], "20261229")
            self.assertEqual(record["volume_unit"], "shares")
            self.assertIn("2026", record["source_url"])

    def test_reject_stale_response_and_table_wrong_schema_and_status(self):
        for market, payload in [("twse", TWSE), ("tpex", TPEX)]:
            variants = []
            for key, value in [("date", "20261228"), ("stat", "none")]:
                data = copy.deepcopy(payload)
                data[key] = value
                variants.append(data)
            data = copy.deepcopy(payload)
            if market == "twse":
                data["tables"][0]["title"] = "115年12月28日 每日收盤行情"
            else:
                data["tables"][0]["date"] = "115/12/28"
            variants.append(data)
            data = copy.deepcopy(payload)
            data["tables"][0]["fields"] = ["成交張數" if item == "成交股數" else item
                                           for item in data["tables"][0]["fields"]]
            variants.append(data)
            data = copy.deepcopy(payload)
            data["tables"].append(copy.deepcopy(data["tables"][0]))
            variants.append(data)
            for data in variants:
                with self.subTest(market=market, data=data), self.assertRaises(ValueError):
                    m.parse_dated_stock_rows(data, market, DATE)

    def test_duplicate_invalid_or_incomplete_never_selected(self):
        for bad_value in ("--", "NaN", "1.5", True, "-1"):
            data = copy.deepcopy(TPEX)
            data["tables"][0]["data"][0][-1] = bad_value
            self.assertNotIn("8358", m.parse_dated_stock_rows(data, "tpex", DATE))
        data = copy.deepcopy(TPEX)
        data["tables"][0]["data"][0][4] = "243.5"  # Yahoo's invalid high
        self.assertNotIn("8358", m.parse_dated_stock_rows(data, "tpex", DATE))
        data = copy.deepcopy(TPEX)
        data["tables"][0]["data"].append(["8358"])  # incomplete duplicate still invalidates ticker
        self.assertNotIn("8358", m.parse_dated_stock_rows(data, "tpex", DATE))
        self.assertIn("3081", m.parse_dated_stock_rows(data, "tpex", DATE))

    def test_real_fetch_uses_dated_endpoint_and_exact_market(self):
        response = Mock()
        response.json.return_value = TPEX
        with patch.object(m.requests, "get", return_value=response) as get:
            result = m.fetch_tpex_stock_day("8358", DATE)
            self.assertEqual(result["volume"], 6983333)
            get.assert_called_once_with(m.TPEX_DATED_DAILY,
                params={"date": "2026/12/29", "response": "json"}, headers=m.HEADERS, timeout=25)

    def test_update_uses_official_over_bad_and_valid_yahoo_once_per_market(self):
        stocks = {"8046": "8046.TW", "8358": "8358.TWO", "3081": "3081.TWO"}
        config = {"sectors": [{"stocks": [{"ticker": k} for k in stocks]}]}
        history = {"benchmark": {"rows": [row("2026-12-28")]},
                   "stocks": {k: {"symbol": v, "rows": [row("2026-12-28")]} for k, v in stocks.items()}}
        yahoo = {
            "^TWII": row(),
            "8046.TW": dict(date=DATE, open=464.5, high=497.5, low=462.5, close=498.5, volume=1),
            "8358.TWO": dict(date=DATE, open=229, high=243.5, low=226.5, close=244, volume=1),
            "3081.TWO": dict(date=DATE, open=1280, high=1320, low=1275, close=1300, volume=1),
        }
        def get(url, **kwargs):
            response = Mock()
            response.json.return_value = TWSE if url == m.TWSE_DATED_DAILY else TPEX
            return response
        with patch.object(m, "read_json", return_value=history), \
             patch.object(m, "yahoo_rows", side_effect=lambda symbol, days: [yahoo[symbol]]), \
             patch.object(m, "fetch_twse_benchmark_rows", return_value=[row()]), \
             patch.object(m.requests, "get", side_effect=get) as http, \
             patch.object(m, "fetch_official_snapshot") as snapshot, \
             patch.object(m, "write_json") as writer:
            updated = m.update_history(config)
            self.assertEqual(http.call_count, 2)
            snapshot.assert_not_called()
            writer.assert_called_once()
        for ticker, high, volume in [("8046", 498.5, 12522406), ("8358", 244, 6983333), ("3081", 1325, 10123456)]:
            result = updated["stocks"][ticker]["rows"][-1]
            self.assertEqual((result["high"], result["volume"]), (high, volume))
            self.assertIn("dated-daily", result["source"])

    def test_historical_yahoo_does_not_replace_verified_dated_daily(self):
        official = m.parse_dated_stock_rows(TPEX, "tpex", DATE)["8358"]
        yahoo = dict(official, high=245, source="yahoo-chart")
        self.assertEqual(m.merge_stock_rows("8358", [official], [yahoo], "2026-12-30"), [official])


if __name__ == "__main__":
    unittest.main()
