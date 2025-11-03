"""
this class represents the father class of animal  in a zoo. it contains basic information about the animal such as its weight and color.
"""
class Animal:

    CALORIES_PER_100G = 10  # Constant representing calories needed per 100G of animal weight
    def __init__(self, color, weight):
        """
        Initialize an Animal instance.

        Args:
            weight (float): The weight of the animal in grams.
            color (str): The color of the animal.
        """
        self._weight = weight
        self._color = color

    def get_weight(self):
        """
        Get the weight of the animal.

        Returns:
            float: The weight of the animal.
        """
        return self._weight

    def get_color(self):
        """
        Get the color of the animal.

        Returns:
            str: The color of the animal.
        """
        return self._color
    
    def __eq__(self, value):
        """
        Check if two Animal instances are equal based on weight and color.

        Args:
            value (Animal): The other Animal instance to compare.
        Returns:
            bool: True if both animals have the same weight and color, False otherwise.
        """
        if not isinstance(value, Animal):
            return False
        return self._weight == value._weight and self._color == value._color

    def __str__(self):
        """
        Get a string representation of the Animal instance.

        Returns:
            str: A string describing the animal's weight and color.
        """
        return f"Animal(weight: {self._weight}, color: {self._color})"

    def daily_calories(self):
        """
        Calculate the daily calorie needs of the animal.

        Returns:
            float: The daily calorie needs of the animal.
        """
        return (self._weight / 100) * self.CALORIES_PER_100G
