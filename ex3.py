class NotSleeping:
    """A class for a man who counts sheep"""

    def __init__(self, name: str, count_sheeps: int = 0) -> None:
        """Initialization with the name and initial number of sheep"""
        self.name = name
        self.count_sheeps = count_sheeps

    def add_sheep(self) -> None:
        """Increases the number of sheep by 1"""
        self.count_sheeps += 1

    def lost(self) -> None:
        """Resets the sheep count (the man has lost his way)"""
        self.count_sheeps = 0

    def get_count_sheeps(self) -> int:
        """Returns the current number of sheep"""
        return self.count_sheeps


