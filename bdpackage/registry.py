"""Represent people and load a birthday registry from a CSV file."""

import csv
from datetime import datetime
from pathlib import Path


CSV_PATH = Path(__file__).resolve().parent.parent / "birthdays.csv"


class Person:

    def __init__(self, name, birthday):
        self.set_name(name)
        self.set_birthday(birthday)

    def get_name(self):
        return self._name

    def get_birthday(self):
        return self._birthday

    def set_name(self, name):
        self._name = name

    def set_birthday(self, birthday):
        self._birthday = birthday

    def __str__(self):
        return f"{self.get_name()}'s birthday is {self.get_birthday()}."


class VIPContact(Person):

    def __init__(self, name, birthday, notes):
        super().__init__(name, birthday)
        self.notes = notes

    def get_notes(self):
        return self.notes

    def __str__(self):
        return f"{super().__str__()} | Notes: {self.notes}"


class BirthdayRegistry:

    def __init__(self, csv_path=CSV_PATH):
        self.csv_path = Path(csv_path)
        self.contacts = []
        self.load_birthdays()

    @classmethod
    def from_csv(cls, csv_path):
        return cls(csv_path)

    @staticmethod
    def validate_name(name):
        if not isinstance(name, str):
            return False
        name = name.strip()
        return len(name) > 3 and " " in name

    @staticmethod
    def validate_date(date_str):
        if not isinstance(date_str, str):
            return False
        try:
            datetime.strptime(date_str.strip(), "%m/%d/%Y")
        except ValueError:
            return False
        return True

    def load_birthdays(self):
        contacts = []
        with self.csv_path.open(newline="", encoding="utf-8") as csv_file:
            reader = csv.reader(csv_file, skipinitialspace=True)
            columns = [column.strip() for column in next(reader, [])]
            for values in reader:
                row = dict(zip(columns, values))
                name = row.get("Name")
                birthday = row.get("Birthday")
                if not (
                    self.validate_name(name) and self.validate_date(birthday)
                ):
                    continue

                name = name.strip()
                birthday = birthday.strip()
                notes = row.get("Notes", "").strip()
                if notes:
                    contacts.append(VIPContact(name, birthday, notes))
                else:
                    contacts.append(Person(name, birthday))
        self.contacts = contacts

    def get_names(self):
        names = (contact.get_name() for contact in self.contacts)
        return list(dict.fromkeys(names))

    def get_birthdays(self):
        return {
            contact.get_name(): contact.get_birthday()
            for contact in self.contacts
        }

    def find_person(self, name):
        for contact in reversed(self.contacts):
            if contact.get_name() == name:
                return contact
        return None
