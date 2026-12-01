"""Represent people and load a birthday registry from a CSV file."""

import csv
from pathlib import Path


CSV_PATH = Path(__file__).resolve().parent.parent / "birthdays.csv"


class Person:

    def __init__(self, name, birthday):
        self.set_name(name)
        self.set_birthday(birthday)

    def get_name(self):
        return self.__name

    def get_birthday(self):
        return self.__birthday

    def set_name(self, name):
        self.__name = name

    def set_birthday(self, birthday):
        self.__birthday = birthday

    def __str__(self):
        return f"{self.get_name()}'s birthday is {self.get_birthday()}."


class VIPContact(Person):

    def __init__(self, name, birthday, notes):
        super().__init__(name, birthday)
        self.notes = notes

    def __str__(self):
        return f"{super().__str__()} | Notes: {self.notes}"


class BirthdayRegistry:

    def __init__(self, csv_path=CSV_PATH):
        self.csv_path = Path(csv_path)
        self.people = {}
        self.load_birthdays()

    def load_birthdays(self):
        with self.csv_path.open(newline="", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file)
            people = {
                row["Name"]: Person(row["Name"], row["Birthday"])
                for row in reader
            }
        self.people = people

    def get_names(self):
        return list(self.people)

    def get_birthdays(self):
        return {
            name: person.get_birthday()
            for name, person in self.people.items()
        }

    def find_person(self, name):
        return self.people.get(name)
