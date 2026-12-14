import unittest

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from keylogger_lab import format_event


class FormatEventTests(unittest.TestCase):
    def test_formats_event_fields(self):
        result = format_event("2026-12-13T10:00:00+00:00", "CHAR", "a")
        self.assertEqual(
            result,
            "2026-12-13T10:00:00+00:00 | CHAR | a",
        )

    def test_escapes_newlines(self):
        result = format_event("timestamp", "KEY", "line1\nline2")
        self.assertEqual(result, "timestamp | KEY | line1\\nline2")

    def test_escapes_backslashes(self):
        result = format_event("timestamp", "KEY", "a\\b")
        self.assertEqual(result, "timestamp | KEY | a\\\\b")


if __name__ == "__main__":
    unittest.main()
