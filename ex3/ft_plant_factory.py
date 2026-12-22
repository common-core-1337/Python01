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
    plant_sp: list[tuple[str, float, int, float]] = [
        ("Rose", 25.0, 30, 0.8),
        ("Oak", 200.0, 365, 0.8),
        ("Cactus", 5.0, 90, 0.8),
        ("Sunflower", 80.0, 45, 0.8),
        ("Fern", 15.0, 120, 0.8)
    ]
    plant: list[Plant] = [
        Plant(name, height, age, ry)
        for name, height, age, ry in plant_sp
    ]
    print("=== Plant Factory Output ===")
    for item in plant:
        print("Created:", end=" ")
        item.show()
