"""Intermediate to advanced Python interview patterns."""

from contextlib import contextmanager
from functools import wraps
from time import perf_counter
from typing import Iterator, Protocol


def timer(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        started = perf_counter()
        result = function(*args, **kwargs)
        print(f"{function.__name__} took {perf_counter() - started:.6f}s")
        return result

    return wrapper


@timer
def square_numbers(limit: int) -> list[int]:
    return [number * number for number in range(limit)]


def fibonacci() -> Iterator[int]:
    first, second = 0, 1
    while True:
        yield first
        first, second = second, first + second


@contextmanager
def timed_operation(name: str) -> Iterator[None]:
    started = perf_counter()
    try:
        yield
    finally:
        print(f"{name}: {perf_counter() - started:.6f}s")


class Speaker(Protocol):
    def speak(self) -> str:
        """Return a spoken message."""


class Employee:
    def speak(self) -> str:
        return "Hello"


def make_counter(start: int = 0):
    # Closure retains a separate state for each call to make_counter.
    count = start

    def increment():
        nonlocal count
        count += 1
        return count

    return increment


def hash_and_mutability_demo():
    immutable = ("tuple", 1)
    mutable = ["tuple", 1]
    print("tuple hash:", hash(immutable))
    try:
        print(hash(mutable))
    except TypeError as error:
        print("list cannot be hashed:", error)


if __name__ == "__main__":
    print("squares:", square_numbers(5))

    fib = fibonacci()
    print("fibonacci:", [next(fib) for _ in range(8)])

    counter = make_counter()
    print("counter:", counter(), counter())

    with timed_operation("example"):
        sum(range(1000))

    speaker: Speaker = Employee()
    print("protocol:", speaker.speak())
    hash_and_mutability_demo()

