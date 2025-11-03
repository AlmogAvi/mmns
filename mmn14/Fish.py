"""
Fish class - subclass of Animal.
"""

from Animal import Animal

class Fish(Animal):
    """Represents a fish living in salted or sweet water."""

    SALTED_REDUCTION = 50

    def __init__(self, color, weight, water_type):
        """
        Initializes a fish.
        :param color: str
        :param weight: int
        :param water_type: str ('salted' or 'sweet')
        """
        super().__init__(color, weight)
        self._water_type = water_type

    def get_water_type(self):
        """Returns the type of water ('salted' or 'sweet')."""
        return self._water_type

    def daily_calories(self):
        """Calculates calories and reduces if salted."""
        base = super().daily_calories()
        if self._water_type == "salted":
            base -= self.SALTED_REDUCTION
        return base

    def __eq__(self, other):
        if not isinstance(other, Fish):
            return NotImplemented
        return super().__eq__(other) and self._water_type == other._water_type

    def __str__(self):
        return f"{super().__str__()}, water_type: {self._water_type}"
