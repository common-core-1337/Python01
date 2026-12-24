#!/usr/bin/env python3

class Plant:
    GROWTH_RATE: float = 2.1

    class Stats:
        def __init__(self) -> None:
            self._grow_calls: int = 0
            self._age_calls: int = 0
            self._show_calls: int = 0

        def record_grow(self) -> None:
            self._grow_calls += 1

        def record_age(self) -> None:
            self._age_calls += 1

        def record_show(self) -> None:
            self._show_calls += 1

        def display(self) -> None:
            print(
                f"Stats: {self._grow_calls} grow, "
                f"{self._age_calls} age, {self._show_calls} show"
            )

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
        self._stats = self.Stats()

    @staticmethod
    def is_older_than_year(days: int) -> bool:
        return days > 365

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def get_stats(self) -> "Plant.Stats":
        return self._stats

    def set_height(self, new_height: float) -> bool:
        if new_height >= 0:
            self._height = new_height
            return True
        print(f"{self._name}: Error, height can't be negative")
        return False

    def set_age(self, new_age: int) -> bool:
        if new_age >= 0:
            self._age = new_age
            return True
        print(f"{self._name}: Error, age can't be negative")
        return False

    def grow(self) -> None:
        self._height = round(self._height + self.GROWTH_RATE, 1)
        self._stats.record_grow()

    def age(self) -> None:
        self._age += 1
        self._stats.record_age()

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._age} days old")
        self._stats.record_show()

    def show_extra_analytics(self) -> None:
        pass


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.bloomed: bool = False

    def bloom(self) -> None:
        self.bloomed = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if self.bloomed:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")


class Seed(Flower):
    def __init__(
            self,
            name: str,
            height: float,
            age: int,
            color: str,
            seeds: int,
    ) -> None:
        super().__init__(name, height, age, color)
        if seeds >= 0:
            self._seed_count = seeds
        else:
            self._seed_count = 0
        self.seeds = 0

    def bloom(self) -> None:
        super().bloom()
        self.seeds = self._seed_count

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.seeds}")


class Tree(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        trunk_diameter: float,
    ) -> None:
        super().__init__(name, height, age)
        if trunk_diameter >= 0:
            self.trunk_diameter = trunk_diameter
        else:
            self.trunk_diameter = 0.0
        self._shade_calls: int = 0

    def produce_shade(self) -> None:
        print(
            f"Tree {self._name} now produces a "
            f"shade of {self.get_height()}cm long and"
            f" {self.trunk_diameter}cm wide."
        )
        self._shade_calls += 1

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")

    def get_shade_calls(self) -> int:
        return self._shade_calls

    def show_extra_analytics(self) -> None:
        print(f"{self._shade_calls} shade")


def display_analytics(plant: Plant) -> None:
    plant.get_stats().display()
    plant.show_extra_analytics()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_older_than_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older_than_year(400)}")
    print("\n=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    display_analytics(rose)
    rose.grow()
    rose.bloom()
    rose.show()
    display_analytics(rose)
    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    display_analytics(oak)
    oak.produce_shade()
    display_analytics(oak)
    print("\n=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow", 42)
    sunflower.show()
    sunflower.age()
    sunflower.grow()
    sunflower.bloom()
    sunflower.show()
    display_analytics(sunflower)
    print("\n=== Anonymous")
    anonymous = Plant.create_anonymous()
    anonymous.show()
    display_analytics(anonymous)
