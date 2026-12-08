import json
import os
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch, Mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import update_data


class DatedReplayTests(unittest.TestCase):
    def test_only_explicit_main_request_push_is_replayed(self):
        today = date(2026, 12, 8)
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            request = root / "ops/market-data-watchdog.json"
            request.parent.mkdir()
            request.write_text(json.dumps({"mode": "historical_close_replay", "requested_for": "2026-12-07", "replay_for": "2026-12-07"}))
            payload = root / "push.json"
            push = {"ref": "refs/heads/main", "head_commit": {"modified": ["ops/market-data-watchdog.json"]}}
            payload.write_text(json.dumps(push))
            with patch.object(update_data, "ROOT", root), patch.dict(os.environ, {
                "GITHUB_EVENT_NAME": "push", "GITHUB_EVENT_PATH": str(payload), "GITHUB_SHA": ""
            }):
                self.assertEqual(update_data.replay_market_date(today), "2026-12-07")
                with patch.dict(os.environ, {"GITHUB_EVENT_NAME": "schedule"}):
                    self.assertIsNone(update_data.replay_market_date(today))
                push["head_commit"]["modified"] = ["README.md"]
                payload.write_text(json.dumps(push))
                self.assertIsNone(update_data.replay_market_date(today))
                push["after"] = "a" * 40
                push["head_commit"] = {}
                payload.write_text(json.dumps(push))
                with patch("subprocess.run", return_value=Mock(stdout="ops/market-data-watchdog.json\n")):
                    self.assertEqual(update_data.replay_market_date(today), "2026-12-07")

    def test_exact_official_date_and_no_publication_regression(self):
        target = "2026-12-07"
        update_data.validate_replay_date(target, {"2026-12-04", target}, "2026-12-04")
        for official, recorded in [
            ({"2026-12-04"}, "2026-12-04"),
            ({target, "2026-12-08"}, "2026-12-04"),
            ({target}, "2026-12-08"),
        ]:
            with self.assertRaises(ValueError):
                update_data.validate_replay_date(target, official, recorded)
