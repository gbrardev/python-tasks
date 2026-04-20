from __future__ import annotations

import re
from collections import Counter, defaultdict
from datetime import datetime
from functools import lru_cache


def most_common_word(text: str, stopwords: set[str] | None = None) -> str | None:
    words = re.findall(r"[a-z']+", text.lower())
    if stopwords:
        words = [w for w in words if w not in stopwords]
    if not words:
        return None
    return Counter(words).most_common(1)[0][0]


def merge_intervals(intervals):
    if len(intervals) == 0:
        return []
    intervals.sort()

    merged = [intervals[0]]
    for current in intervals[1:]:
        last = merged[-1]
        if last[1] >= current[0]:
            last[1] = max(last[1], current[1])
        else:
            merged.append(current)
    return merged


class Logger:
    LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR"}

    def __init__(self):
        self.entries: list[dict] = []

    def log(self, message: str, level: str = "INFO"):
        level = level.upper()
        if level not in self.LEVELS:
            raise ValueError(f"bad log level: {level}")
        self.entries.append({
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "level": level,
            "message": message,
        })

    def get_logs(self, level: str | None = None) -> list[dict]:
        if level is None:
            return list(self.entries)
        return [e for e in self.entries if e["level"] == level.upper()]

    def search(self, keyword: str) -> list[dict]:
        return [e for e in self.entries if keyword.lower() in e["message"].lower()]


def fib_recursive(n: int) -> int:
    if n < 0:
        raise ValueError("n must be >= 0")
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


def fib_iterative(n: int) -> int:
    if n < 0:
        raise ValueError("n must be >= 0")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


@lru_cache(maxsize=None)
def fib_memoized(n: int) -> int:
    if n < 0:
        raise ValueError("n must be >= 0")
    if n <= 1:
        return n
    return fib_memoized(n - 1) + fib_memoized(n - 2)


def group_anagrams(words: list[str]) -> list[list[str]]:
    groups: dict[tuple, list[str]] = defaultdict(list)
    for word in words:
        key = tuple(sorted(word.lower()))
        groups[key].append(word)
    return list(groups.values())


if __name__ == "__main__":
    print(most_common_word("the cat sat on the mat", stopwords={"the", "on"}))
    print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))

    logger = Logger()
    logger.log("app started")
    logger.log("something looks off", "WARNING")
    logger.log("database connection failed", "ERROR")
    print(logger.get_logs("WARNING"))
    print(logger.search("failed"))

    print([fib_iterative(i) for i in range(10)])
    print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
