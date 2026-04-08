class NotSleeping:
    """A class for a man who counts sheep"""

    def __init__(self, name: str, count_sheeps: int = 0) -> None:
        """Initialization with the name and initial number of sheep"""
        self.name = name
        self.count_sheeps = count_sheeps

    def add_sheep(self) -> None:
        """Increases the number of sheep by 1"""
        self.count_sheeps += 1

