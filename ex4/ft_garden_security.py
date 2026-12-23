#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        if height >= 0:
            self._height = height
        else:
            print("Height update rejected")
            self._height = 0.0
        if age >= 0:
            self._age = age
        else:
            print("Age update rejected")
            self._age = 0

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, new_height: float) -> bool:
        if new_height >= 0:
            self._height = new_height
            return True
        else:
            print(f"{self._name}: Error, height can't be negative")
            return False

    def set_age(self, new_age: int) -> bool:
        if new_age >= 0:
            self._age = new_age
            return True
        else:
            print(f"{self._name}: Error, age can't be negative")
            return False

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print("Plant created:", end=" ")
    rose.show()
    if rose.set_height(25):
        print(f"Height updated: {rose.get_height()}cm")
    else:
        print("Height update rejected")
    if rose.set_age(30):
        print(f"Age updated: {rose.get_age()} days")
    else:
        print("Age update rejected")
    if rose.set_height(-5):
        print(f"Height updated: {rose.get_height()}")
    else:
        print("Height update rejected")
    if rose.set_age(-6):
        print(f"Age updated: {rose.get_age()} days")
    else:
        print("Age update rejected")
    print("Current state:", end=" ")
    rose.show()
