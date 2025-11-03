"""
Utility functions for managing a list of Animal objects.
"""

from Parrot import Parrot
from Bird import Bird
from Fish import Fish
from Snake import Snake
from Animal import Animal


def average_calories(animals):
    """
    Returns average daily calories for a list of animals.
    """
    if not animals:
        return 0
    total = sum(a.daily_calories() for a in animals)
    return total / len(animals)


def how_many_talking_parrots(animals):
    """
    Counts how many parrots in the list can talk.
    """
    return sum(1 for a in animals if isinstance(a, Parrot) and a.get_is_talking())


def how_many_animal_type(animals):
    """
    Returns a dict with animal type counts: Bird, Fish, Reptile, Other.
    """
    result = {"Bird": 0, "Fish": 0, "Reptile": 0, "Other": 0}
    for a in animals:
        if isinstance(a, Bird):
            result["Bird"] += 1
        elif isinstance(a, Fish):
            result["Fish"] += 1
        elif isinstance(a, Snake):
            result["Reptile"] += 1
        else:
            result["Other"] += 1
    return result


def top_calories(animals):
    """
    Returns the animal with the highest daily calories.
    If multiple, returns the last one found.
    """
    if not animals:
        return None
    max_cal = max(a.daily_calories() for a in animals)
    # return last matching one
    for a in reversed(animals):
        if a.daily_calories() == max_cal:
            return a


def only_unique_animals(animals):
    """
    Returns a list of 'special' animals: talking parrots or venomous snakes.
    Returns None if there are none.
    """
    unique = [a for a in animals if
              (isinstance(a, Parrot) and a.get_is_talking()) or
              (isinstance(a, Snake) and a.get_is_venomous())]
    return unique if unique else None
