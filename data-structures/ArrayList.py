"""
Implementation can be extended with load factor.
"""

from typing import Any


class ArrayList:
    def __init__(self, capacity: int) -> None:
        self.capacity: int = capacity
        self.data: list[Any] = [None] * capacity
        self.length: int = 0

    def add(self, value: int) -> None:
        if self.length == self.capacity:
            self._resize()
        self.data[self.length] = value
        self.length += 1

    def get(self, index: int) -> Any:
        if index < 0 or index >= self.length:
            raise IndexError("out of bounds")
        return self.data[index]

    def set(self, index: int, value: Any) -> None:
        if index < 0 or index >= self.length:
            raise IndexError("out of bounds")
        self.data[index] = value

    def remove(self, index: int) -> None:
        if index < 0 or index >= self.length:
            raise IndexError("out of bounds")
        for i in range(index, self.length - 1):
            self.data[i] = self.data[i + 1]
        self.data[self.length - 1] = None

    def _resize(self) -> None:
        self.capacity *= 2
        new_data = [None] * self.capacity
        for i in range(self.length):
            new_data[i] = self.data[i]
        self.data = new_data

    def __repr__(self) -> str:
        return str(self.data)


if __name__ == "__main__":
    lst = ArrayList(2)
    print(lst)
    lst.add(1)
    lst.add(2)
    print(lst)
    lst.add(3)
    lst.add(4)
    print(lst)
    lst.add(5)
    print(lst)
    lst.set(3, 3)
    print(lst)
    lst.remove(3)
    print(lst)
    print(lst.get(2))
