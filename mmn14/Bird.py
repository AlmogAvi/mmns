""" bird.py a class representing a bird in the zoo, inheriting from the animal class.
   it contains additional information about the bird such as is it fly.
"""
from Animal import Animal
class Bird(Animal):

    EXTRA_CALORIES_IF_FLYING_PER_100G =  100 # Extra calories needed if the bird can fly"""
    def __init__(self, weight, color, is_flynig):
        """
        Initialize a Bird instance.

        Args:
            weight (float): The weight of the bird in grams.
            color (str): The color of the bird.
            can_fly (bool): Indicates whether the bird can fly.
        """
        super().__init__(weight, color)
        self._is_flying = is_flynig


    def get_is_flying(self):
        """
        Check if the bird can fly.

        Returns:
            bool: True if the bird can fly, False otherwise.
        """
        return self._is_flying

    def daily_calories(self):
        """
        Calculate the daily calorie needs of the bird, considering if it can fly.

        Returns:
            float: The daily calorie needs of the bird.
        """
        base_calories = super().daily_calories()
        if self._is_flying:
            return base_calories + Bird.EXTRA_CALORIES_IF_FLYING_PER_100G
        return base_calories
    
    def __eq__(self, value):
        """
        Check if two Bird instances are equal based on weight, color, and flying ability.

        Args:
            value (Bird): The other Bird instance to compare.
        Returns:
            bool: True if both birds have the same weight, color, and flying ability, False otherwise.
        """
        if not isinstance(value, Bird):
            return False
        return super().__eq__(value) and self._is_flying == value._is_flying
    
    def __str__(self):
        """
        Get a string representation of the Bird instance.
        
        Returns:
            str: A string describing the bird's weight, color, and flying ability.
        """
        return f"{super().__str__()}, can fly: {self._is_flying}"