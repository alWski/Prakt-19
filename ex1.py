class Dog:
    """A class describing a dog"""

    def __init__(self, name: str) -> None:
        self.name = name

    def say(self) -> None:
        print("Гав!")

    def __str__(self) -> str:
        return self.name

