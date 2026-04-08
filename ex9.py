class StrandsDNA:
    """A class for storing DNA strands"""

    def __init__(self) -> None:
        self.all_strands = []

    def add_strands(self, strands: str) -> None:
        self.all_strands.extend(strands.split())

    def get_max_strands(self) -> str:
        if not self.all_strands:
            return ''

        max_length = max(len(strand) for strand in self.all_strands)
        max_strands = {strand for strand in self.all_strands if len(strand) == max_length}
        return ' '.join(sorted(max_strands))

    def __str__(self) -> str:
        return ' '.join(self.all_strands)

    def __repr__(self) -> str:
        return self.__str__()
