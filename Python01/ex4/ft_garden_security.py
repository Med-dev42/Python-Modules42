class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = 0.0
        self._age = 0
        self.set_age(age)
        self.set_height(height)

    def set_age(self, age: int) -> bool:
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            return False
        else:
            self._age = age
            return True

    def set_height(self, height: float) -> bool:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            return False
        else:
            self._height = height
            return True

    def get_age(self) -> int:
        return self._age

    def get_height(self) -> float:
        return self._height

    def grow(self) -> None:
        self._height += 0.8

    def age(self) -> None:
        self._age += 1

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._age} days old")


if __name__ == "__main__":

    print("=== Garden Security System ===")
    p = Plant("Rose", 15.0, 10)
    print("Plant created:", end=" ")
    p.show()

    p.set_height(25.0)
    print("\nHeight updated: 25cm")
    p.set_age(30)
    print("Age updated: 30 days\n")
    if not p.set_height(-3):
        print("Height update rejected")
    if not p.set_age(-2):
        print("Age update rejected")
    print("\nCurrent state:", end=" ")
    p.show()
