"""
Parrot class - subclass of Bird.
"""

from Bird import Bird

class Parrot(Bird):
    """Represents a parrot that may also talk."""

    EXTRA_TALKING_CALORIES = 100  # parrots that talk add this to daily calories

    def __init__(self, color, weight, is_flying, is_talking):
        """
        Initializes a parrot.
        :param color: str
        :param weight: int
        :param is_flying: bool
        :param is_talking: bool
        """
        super().__init__(color, weight, is_flying)
        self._is_talking = is_talking

    def get_is_talking(self):
        """Returns True if the parrot talks."""
        return self._is_talking

    def daily_calories(self):
        """Adds extra calories for talking parrots."""
        base = super().daily_calories()
        if self._is_talking:
            base += self.EXTRA_TALKING_CALORIES
        return base

    def __eq__(self, other):
        if not isinstance(other, Parrot):
            return NotImplemented
        return super().__eq__(other) and self._is_talking == other._is_talking

    def __str__(self):
        return f"{super().__str__()}, is_talking: {self._is_talking}"
