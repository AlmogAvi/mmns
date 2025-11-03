"""
Snake class - subclass of Animal.
"""

from Animal import Animal

class Snake(Animal):
    """Represents a snake that may be venomous and has a certain length."""

    BASE_LENGTH = 10
    CAL_PER_EXTRA_CM = 50

    def __init__(self, color, weight, length, is_venomous):
        """
        Initializes a snake.
        :param color: str
        :param weight: int
        :param length: float
        :param is_venomous: bool
        """
        super().__init__(color, weight)
        self._length = length
        self._is_venomous = is_venomous

    def get_length(self):
        """Returns the snake length in cm."""
        return self._length

    def get_is_venomous(self):
        """Returns True if the snake is venomous."""
        return self._is_venomous

    def daily_calories(self):
        """Adds 50 calories per cm beyond 10 cm."""
        base = super().daily_calories()
        if self._length > self.BASE_LENGTH:
            base += (self._length - self.BASE_LENGTH) * self.CAL_PER_EXTRA_CM
        return base

    def __eq__(self, other):
        if not isinstance(other, Snake):
            return NotImplemented
        return (super().__eq__(other)
                and self._length == other._length
                and self._is_venomous == other._is_venomous)

    def __str__(self):
        return f"{super().__str__()}, length: {self._length}, is_venomous: {self._is_venomous}"
