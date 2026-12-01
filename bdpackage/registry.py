"""Represent people and load a birthday registry from a CSV file."""

import csv
from pathlib import Path


CSV_PATH = Path(__file__).resolve().parent.parent / "birthdays.csv"


class Person:

    def __init__(self, name, birthday):
        self.name = name
        self.birthday = birthday

    def __str__(self):
        return f"{self.name}'s birthday is {self.birthday}."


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
            name: person.birthday for name, person in self.people.items()
        }

    def find_person(self, name):
        return self.people.get(name)
