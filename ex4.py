class User:
    """The site user's class"""

    def __init__(
        self,
        id: int,
        nick_name: str,
        first_name: str,
        last_name: str = '',
        middle_name: str = '',
        gender: str = ''
    ) -> None:
        """User initialization"""
        self.id = id
        self.nick_name = nick_name
        self.first_name = first_name
        self.last_name = last_name
        self.middle_name = middle_name
        self.gender = gender

    def update(
        self,
        id: int = None,
        nick_name: str = None,
        first_name: str = None,
        last_name: str = None,
        middle_name: str = None,
        gender: str = None
    ) -> None:
        """Updates the passed user attributes"""
        if id is not None:
            self.id = id
        if nick_name is not None:
            self.nick_name = nick_name
        if first_name is not None:
            self.first_name = first_name
        if last_name is not None:
            self.last_name = last_name
        if middle_name is not None:
            self.middle_name = middle_name
        if gender is not None:
            self.gender = gender

    def __str__(self) -> str:
        """String representation of the user"""
        full_name = self.first_name

        if self.last_name:
            full_name = f"{self.last_name} {full_name}"
        if self.middle_name:
            full_name = f"{full_name} {self.middle_name}"

        result = f"ID: {self.id} LOGIN: {self.nick_name} NAME: {full_name}"

        if self.gender:
            result += f" GENDER: {self.gender}"

        return result

    def __repr__(self) -> str:
        """The view for the list (returns the login)"""
        return self.nick_name

