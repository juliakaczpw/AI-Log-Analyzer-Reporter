from datetime import datetime
from src.parser import LogParser


def test_parses_valid_line():
    parser = LogParser()
    line = "2025-01-01T12:00:00 [ERROR] payment-service - Failed to process payment"
    entry = parser.parse_line(line)
    assert entry is not None
    assert entry.level == "ERROR"
    assert entry.service == "payment-service"
    assert entry.is_error is True
    assert entry.timestamp == datetime(2025, 1, 1, 12, 0, 0)


def test_returns_none_for_invalid():
    parser = LogParser()
    assert parser.parse_line("garbage line") is None
    assert parser.parse_line("") is None