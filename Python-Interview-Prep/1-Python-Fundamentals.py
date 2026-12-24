"""Beginner to intermediate Python interview practice.

Run with: python 1-Python-Fundamentals.py
"""

from dataclasses import dataclass


def fundamentals_demo():
    # Mutability: assigning a new item mutates the list object, not a tuple.
    values = [1, 2, 3]
    alias = values
    alias.append(4)
    assert values == [1, 2, 3, 4]
    assert values is alias

    text = "python interview"
    assert text[:6] == "python"
    assert text[::-1] == "weivretni nohtyp"

    squares = [number * number for number in range(6)]
    assert squares == [0, 1, 4, 9, 16, 25]

    inventory = {"pen": 3, "book": 2}
    inventory["pen"] += 1
    assert inventory["pen"] == 4


def safe_divide(numerator: float, denominator: float) -> float:
    if denominator == 0:
        raise ZeroDivisionError("denominator cannot be zero")
    return numerator / denominator


@dataclass
class Employee:
    name: str
    salary: float

    def yearly_salary(self) -> float:
        return self.salary * 12


def args_demo(*values: int, label: str = "total") -> tuple[str, int]:
    return label, sum(values)


class BankAccount:
    def __init__(self, owner: str, balance: float = 0):
        self.owner = owner
        self._balance = balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("amount must be positive")
        self._balance += amount

    @property
    def balance(self) -> float:
        return self._balance


def practice_questions():
    print("=== Python Fundamentals Practice ===")
    fundamentals_demo()
    print("safe_divide(10, 2):", safe_divide(10, 2))

    try:
        safe_divide(10, 0)
    except ZeroDivisionError as error:
        print("handled:", error)

    employee = Employee("Asha", 50000)
    print("yearly salary:", employee.yearly_salary())
    print("args:", args_demo(1, 2, 3, label="sum"))

    account = BankAccount("Ravi", 100)
    account.deposit(50)
    print("account balance:", account.balance)


if __name__ == "__main__":
    practice_questions()

