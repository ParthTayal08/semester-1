# Worksheet 1.5: Person class

from datetime import date

class Person:
    """
    A person with a name and a date of birth.
    """

    def __init__(self, name, birth):
        """Create a person with a name and a date of birth"""
        if not isinstance(name, str):
            raise TypeError("name must be a string")
        if name == "":
            raise ValueError("name must not be empty")
        if not isinstance(birth, date):
            raise TypeError("birth must be a date")
        self.name = name
        self.birth = birth

    def initials(self):
        """Return the uppercased initials of the persons name"""
        result = ""
        for part in self.name.split():
            result = result + part[0]
        return result.upper()

    def is_birthday(self):
        """Return True if today is the persons birthday and False otherwis"""
        today = date.today()
        return today.month == self.birth.month and today.day == self.birth.day