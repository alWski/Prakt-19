import math


class Point:
    """The class of a point on the plane"""

    def __init__(self, coords=None) -> None:
        """Initialization of a point"""
        if coords is None:
            self.x = 0
            self.y = 0
        else:
            self.x, self.y = coords

    def get_x(self) -> int:
        """Returns the x coordinate"""
        return self.x

    def get_y(self) -> int:
        """Returns the y coordinate"""
        return self.y

    def distance(self, other: "Point") -> float:
        """Returns the distance to another point"""
        return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)

    def sum(self, other: "Point") -> "Point":
        """Returns a new point — the sum of coordinates"""
        return Point((self.x + other.x, self.y + other.y))

    def __str__(self) -> str:
        """String representation of a point"""
        return f"({self.x}; {self.y})"

    def __repr__(self) -> str:
        return self.__str__()
