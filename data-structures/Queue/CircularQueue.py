from typing import Any


class CircularQueue:
    def __init__(self, capacity: int):
        self.capacity: int = capacity
        self.length: int = 0
        self.data: list[Any] = [None] * capacity
        self.head: int | None = None
        self.tail: int | None = None

    def enQueue(self, value: int) -> bool:
        if self.length == self.capacity:
            return False

        self.length += 1
        if self.length == 1:
            self.head = self.tail = 0
            self.data[0] = value
            return True

        assert isinstance(self.tail, int)

        self.tail = (self.tail + 1) % self.capacity
        self.data[self.tail] = value
        return True

    def deQueue(self) -> bool:
        if self.length == 0:
            return False

        assert isinstance(self.head, int)

        self.length -= 1
        self.data[self.head] = None
        if self.length == 0:
            self.head = self.tail = None
            return True

        self.head = (self.head + 1) % self.capacity
        return True

    def Front(self) -> int:
        if self.head is None:
            return -1
        return self.data[self.head]

    def Rear(self) -> int:
        if self.tail is None:
            return -1
        return self.data[self.tail]

    def isEmpty(self) -> bool:
        return self.length == 0

    def isFull(self) -> bool:
        return self.length == self.capacity

    def __repr__(self) -> str:
        return str(self.data)


if __name__ == "__main__":
    q = CircularQueue(5)
    print(q, "Front:", q.Front(), "Rear:", q.Rear())
    q.enQueue(1)
    q.enQueue(2)
    q.enQueue(3)
    q.enQueue(4)
    q.enQueue(5)
    q.enQueue(6)
    print(q, "Front:", q.Front(), "Rear:", q.Rear())
    q.enQueue(7)
    q.enQueue(8)
    print(q, "Front:", q.Front(), "Rear:", q.Rear())
    q.deQueue()
    q.deQueue()
    print(q, "Front:", q.Front(), "Rear:", q.Rear())
    q.enQueue(6)
    q.enQueue(7)
    print(q, "Front:", q.Front(), "Rear:", q.Rear())
