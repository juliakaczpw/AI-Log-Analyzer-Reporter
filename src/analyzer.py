import re
from collections import Counter
from dataclasses import dataclass, field
from typing import Iterable
from src.parser import LogEntry

#potrzebuje klasy przechowujacej wyniki analizy
@dataclass
class AnalysisResult:
    total_entries: int = 0
    by_level: dict = field(default_factory=dict)
    by_service: dict = field(default_factory=dict)
    by_hour: dict = field(default_factory=dict)
    top_errors: list = field(default_factory=list)
    error_rate: float = 0.0


#przechodzi przez wszystkie logi i liczy
class LogAnalyzer:
    """Calculates metrics from parsed log entries."""

    def analyze(self, entries: Iterable[LogEntry]) -> AnalysisResult:
        result = AnalysisResult()
        level_counter = Counter()
        service_counter = Counter()
        hour_counter = Counter()
        error_messages = Counter()

        for entry in entries:
            result.total_entries += 1
            level_counter[entry.level] += 1
            service_counter[entry.service] += 1
            hour_counter[entry.timestamp.hour] += 1

            if entry.is_error:
                normalized = self._normalize_message(entry.message)
                error_messages[normalized] += 1

        result.by_level = dict(level_counter)
        result.by_service = dict(service_counter)
        result.by_hour = dict(hour_counter)
        result.top_errors = error_messages.most_common(10)

        if result.total_entries > 0:
            result.error_rate = level_counter.get("ERROR", 0) / result.total_entries

        return result

#usuwa specific values aby grupowac podobne errory razem
    def _normalize_message(self, msg: str) -> str:
        msg = re.sub(r"user_\d+", "user_X", msg)
        msg = re.sub(r"amount=[\d.]+", "amount=X", msg)
        msg = re.sub(r"service=\S+", "service=X", msg)
        return msg
#zwraca probke problemowych logow do wyslania do ai, max 50 aby byla representative probka
    def get_problem_samples(self, entries: Iterable[LogEntry], max_samples: int = 50) -> list[LogEntry]:
        problems = [e for e in entries if e.level in ("ERROR", "WARNING")]
        if len(problems) > max_samples:
            import random
            return random.sample(problems, max_samples)
        return problems