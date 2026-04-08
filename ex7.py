class TrafficLight:
    """Traffic light class"""

    permissible_values = ['зеленый', 'желтый', 'красный', 'желтый']

    def __init__(self) -> None:
        """Initializing the traffic light"""
        self.current_index = 0
        self.current_signal = self.permissible_values[self.current_index]

    def next_signal(self) -> None:
        """Switches the signal to the next one"""
        self.current_index = (self.current_index + 1) % 4
        self.current_signal = self.permissible_values[self.current_index]
