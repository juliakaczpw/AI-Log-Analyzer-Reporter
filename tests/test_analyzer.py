from datetime import datetime
from src.parser import LogEntry
from src.analyzer import LogAnalyzer


def test_counts_levels():
    entries = [
        LogEntry(datetime(2025, 1, 1, 10), "INFO", "svc", "ok"),
        LogEntry(datetime(2025, 1, 1, 10), "ERROR", "svc", "fail"),
        LogEntry(datetime(2025, 1, 1, 11), "ERROR", "svc", "fail"),
    ]
    result = LogAnalyzer().analyze(entries)
    assert result.total_entries == 3
    assert result.by_level["ERROR"] == 2
    assert result.error_rate == 2 / 3


def test_empty_entries():
    result = LogAnalyzer().analyze([])
    assert result.total_entries == 0
    assert result.error_rate == 0.0