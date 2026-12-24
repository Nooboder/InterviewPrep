"""Common DSA patterns in Python.

These examples are small interview implementations, not a replacement for practice.
"""

from collections import deque


def binary_search(sorted_values: list[int], target: int) -> int:
    low, high = 0, len(sorted_values) - 1
    while low <= high:
        middle = (low + high) // 2
        if sorted_values[middle] == target:
            return middle
        if sorted_values[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return -1


def valid_parentheses(expression: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for character in expression:
        if character in "([{":
            stack.append(character)
        elif character in pairs:
            if not stack or stack.pop() != pairs[character]:
                return False
    return not stack


class ListNode:
    def __init__(self, value: int, next_node=None):
        self.value = value
        self.next = next_node


def reverse_linked_list(head: ListNode | None) -> ListNode | None:
    previous = None
    current = head
    while current:
        following = current.next
        current.next = previous
        previous = current
        current = following
    return previous


def breadth_first(root) -> list:
    if not root:
        return []
    answer = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        answer.append(node.value)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return answer


def coin_change(coins: list[int], amount: int) -> int:
    maximum = amount + 1
    minimum = [maximum] * (amount + 1)
    minimum[0] = 0
    for total in range(1, amount + 1):
        minimum[total] = min(
            (minimum[total - coin] + 1 for coin in coins if coin <= total),
            default=maximum,
        )
    return -1 if minimum[amount] == maximum else minimum[amount]


if __name__ == "__main__":
    assert binary_search([1, 3, 5, 7], 5) == 2
    assert valid_parentheses("{[()]}")
    assert coin_change([1, 2, 5], 11) == 3
    print("DSA checks passed.")

