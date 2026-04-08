class Point:
    """A point on the plane"""

    def __init__(self, coords: tuple[int, int]) -> None:
        self.x = coords[0]
        self.y = coords[1]

    def __str__(self) -> str:
        return f"({self.x}; {self.y})"

    def __repr__(self) -> str:
        return self.__str__()


class Segment:
    """The segment between two points"""

    def __init__(self, p1: Point, p2: Point) -> None:
        self.p1 = p1
        self.p2 = p2
        self.one_intersection = self.check_intersection()

    def check_intersection(self) -> bool:
        crosses_ox = (self.p1.y * self.p2.y) < 0
        crosses_oy = (self.p1.x * self.p2.x) < 0
        return crosses_ox ^ crosses_oy

    def __str__(self) -> str:
        return f"({self.p1}, {self.p2})"

    def __repr__(self) -> str:
        return self.__str__()


class СoordinateSystem:
    """The coordinate system"""

    def __init__(self) -> None:
        self.segments = []

    def add_segment(self, segment: Segment) -> None:
        self.segments.append(segment)

    def axis_intersection(self) -> int:
        return sum(1 for s in self.segments if s.one_intersection)

    def __str__(self) -> str:
        return str(self.segments)

    def __repr__(self) -> str:
        return self.__str__()
