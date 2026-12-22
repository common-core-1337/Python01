#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, _age: int, ry: float) -> None:
        self.name = name
        self.height = height
        self._age = _age
        self.ry = ry

    def grow(self) -> None:
        self.height = round(self.height + self.ry, 1)

    def age(self) -> None:
        self._age += 1

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self._age} days old")


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")
    rose = Plant("Rose", 25, 30, 0.8)
    initial = rose.height
    rose.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.grow()
        rose.age()
        rose.show()
    length = round(rose.height - initial, 1)
    print(f"Growth this week: {length}cm")
