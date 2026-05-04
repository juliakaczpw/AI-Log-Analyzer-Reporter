import re
from dataclasses import dataclass
from datetime import datetime
from typing import Iterator

@dataclass
class LogEntry:
    timestamp: datetime
    level: str
    service: str
    message: str

    @property
    def is_error(self) -> bool:
        return self.level == "ERROR"


class LogParser:
    """Parser for format: <timestamp> [<LEVEL>] <service> - <message>"""

    LOG_PATTERN = re.compile(
        r"^(?P<timestamp>\S+)\s+\[(?P<level>\w+)\]\s+(?P<service>\S+)\s+-\s+(?P<message>.+)$"
    )

#type hint
#robujemy dopasowac regex i zwracamy log on succeed
    def parse_line(self, line: str) -> LogEntry | None:
        match = self.LOG_PATTERN.match(line.strip())
        if not match:
            return None

        try:
            return LogEntry(
                timestamp=datetime.fromisoformat(match.group("timestamp")),
                level=match.group("level"),
                service=match.group("service"),
                message=match.group("message"),
            )
        except ValueError:
            return None

    def parse_file(self, path: str) -> Iterator[LogEntry]:
        with open(path, "r") as f:
            for line in f:
                entry = self.parse_line(line)
                if entry:
                    yield entry