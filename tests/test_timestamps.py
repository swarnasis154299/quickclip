import runpy
import sys
from pathlib import Path

import pytest


@pytest.fixture
def parser(monkeypatch):
    # The parser is pure Python. Load it without the optional FFmpeg bootstrap
    # or changing the quickclip module used elsewhere.
    monkeypatch.setitem(sys.modules, "static_ffmpeg", None)
    return runpy.run_path(str(Path(__file__).resolve().parents[1] / "quickclip.py"))


@pytest.mark.parametrize(
    ("timestamp", "seconds"),
    [("45", 45), ("1:30", 90), ("1:02:10", 3730), ("0:45.5", 45.5)],
)
def test_time_to_seconds(parser, timestamp, seconds):
    assert parser["time_to_seconds"](timestamp) == seconds


def test_time_to_seconds_rejects_non_time(parser):
    with pytest.raises(ValueError, match="bad timestamp"):
        parser["time_to_seconds"]("later")


def test_parse_timestamps_ignores_comment_with_comma(parser, capsys):
    text = "45-50\n  # intro, trailer\n1:30-1:40, 1:02:10-1:02:15"
    assert parser["parse_timestamps"](text) == [(45, 50), (90, 100), (3730, 3735)]
    assert capsys.readouterr().out == ""


@pytest.mark.parametrize(
    ("invalid_range", "diagnostic"),
    [
        ("1:00-0:59", "end is before start"),
        ("1:00-1:00", "end is before start"),
        ("later-1:00", "bad timestamp"),
        ("not a time", "expected start-end"),
    ],
)
def test_parse_timestamps_skips_invalid_range_and_continues(
    parser, capsys, invalid_range, diagnostic
):
    assert parser["parse_timestamps"](f"45-50, {invalid_range}, 1:30-1:40") == [
        (45, 50), (90, 100)
    ]
    assert diagnostic in capsys.readouterr().out
