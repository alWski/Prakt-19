class Game:
    """Basketball game class"""

    def __init__(self, teams: dict[str, str]) -> None:
        """Initialization of the game with commands"""
        self.command1 = teams['command1']
        self.command2 = teams['command2']
        self.score1 = 0
        self.score2 = 0

    def ball_thrown(self, command: int, points: int) -> None:
        """Adds points to the team"""
        if command == 1:
            self.score1 += points
        elif command == 2:
            self.score2 += points

    def get_score(self) -> tuple[int, int]:
        """Returns the current account"""
        return self.score1, self.score2

    def get_winner(self) -> str:
        """Returns the winner or a 'Draw'"""
        if self.score1 > self.score2:
            return self.command1
        elif self.score2 > self.score1:
            return self.command2
        return 'Ничья'
