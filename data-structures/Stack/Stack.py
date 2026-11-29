"""Implement Stack"""

from __future__ import annotations

from typing import Any


class Node:
    def __init__(self, value: Any, prev: Node | None = None):
        self.value: int = value
        self.prev: Node | None = prev

    def __repr__(self):
        return f"Node({self.value})"


class Stack:
    def __init__(self):
        self.head: Node | None = None
        self.length: int = 0

    # Time Comeplexity: O(1)
    # Space Complexity: O(1)
    def push(self, value: Any):
        node = Node(value)
        self.length += 1
        if self.length == 1:
            self.head = node
            return

        node.prev = self.head
        self.head = node

    # Time Comeplexity: O(1)
    # Space Complexity: O(1)
    def pop(self) -> Any:
        if self.length == 0:
            return None

        assert self.head is not None

        self.length -= 1
        head = self.head
        self.head = self.head.prev
        return head.value

    # Time Comeplexity: O(1)
    # Space Complexity: O(1)
    def peek(self) -> Any:
        if self.length == 0:
            return None

        assert self.head is not None

        return self.head.value

    def __repr__(self):
        s = []
        curr = self.head
        while curr:
            s.append(f"{curr} =>")
            curr = curr.prev
        s.append("None")
        return " ".join(s)


if __name__ == "__main__":
    stack = Stack()
    print("Init:", stack)
    stack.push(1)
    print("Push:", stack)
    stack.push(2)
    print("Push:", stack)
    stack.push(3)
    print("Push:", stack)
    stack.push(4)
    print("Push:", stack)
    print("Peek:", stack.peek())
    stack.pop()
    print("Pop:", stack)
    stack.pop()
    print("Pop:", stack)
    stack.pop()
    print("Pop:", stack)
    stack.pop()
    print("Pop:", stack)
    print("Peek:", stack.peek())
