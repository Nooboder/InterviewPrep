"""Common Python coding interview problems with reference solutions."""

from collections import Counter
from typing import Iterable


def two_sum(numbers: list[int], target: int) -> list[int] | None:
    seen: dict[int, int] = {}
    for index, number in enumerate(numbers):
        other = target - number
        if other in seen:
            return [seen[other], index]
        seen[number] = index
    return None


def longest_unique_substring(text: str) -> int:
    positions: dict[str, int] = {}
    start = longest = 0
    for index, character in enumerate(text):
        if character in positions and positions[character] >= start:
            start = positions[character] + 1
        positions[character] = index
        longest = max(longest, index - start + 1)
    return longest


def is_anagram(first: str, second: str) -> bool:
    return Counter(first.lower()) == Counter(second.lower())


def flatten(items: Iterable):
    for item in items:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item


def missing_number(numbers: list[int]) -> int:
    n = len(numbers)
    return n * (n + 1) // 2 - sum(numbers)


def run_checks():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert longest_unique_substring("abcabcbb") == 3
    assert is_anagram("Listen", "silent")
    assert list(flatten([1, [2, [3, 4], 5], 6])) == [1, 2, 3, 4, 5, 6]
    assert missing_number([3, 0, 1]) == 2
    print("Coding challenge checks passed.")


if __name__ == "__main__":
    run_checks()

