"""Offline unit tests."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from contextlib import redirect_stdout
from io import StringIO
import json
import tempfile
import unittest

import ig_profile_lint

PROFILE = {
    "handle": "sample", "bio": "We build small robots. Visit our build guide.",
    "link": "https://example.org/builds", "caption": "A tiny rover #robots",
    "hashtags": ["robots", "#builds"], "daily_dm_count": 50,
}


class ProfileLintTests(unittest.TestCase):
    def test_clean_profile_strict(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "profile.json"
            path.write_text(json.dumps(PROFILE), encoding="utf-8")
            output = StringIO()
            with redirect_stdout(output):
                self.assertEqual(ig_profile_lint.main([str(path), "--strict", "--json"]), 0)
        report = json.loads(output.getvalue())
        self.assertTrue(report["passed"])
        self.assertEqual(report["bio_score"], 100)
        self.assertEqual(report["hashtag_count"], 2)

    def test_hashtag_boundaries(self):
        for count in (5, 6, 15, 16, 30, 31):
            with self.subTest(count=count):
                report = ig_profile_lint.audit({
                    **PROFILE, "caption": "", "hashtags": [f"tag{i}" for i in range(count)]
                })
                self.assertEqual(report["hashtag_count"], count)
                self.assertEqual(bool(report["recommendations"]), count > 5)
                self.assertEqual(bool(report["warnings"]), 15 < count <= 30)
                self.assertEqual(bool(report["errors"]), count > 30)

    def test_unsafe_dm_empty_bio_and_caption_length(self):
        report = ig_profile_lint.audit({**PROFILE, "daily_dm_count": 51, "bio": " ", "caption": "x" * 2201})
        self.assertEqual(set(report["errors"]), {"unsafe-dm-burst", "empty-bio", "caption-too-long"})
        self.assertNotIn("caption-too-long", ig_profile_lint.audit({**PROFILE, "caption": "x" * 2200})["errors"])
