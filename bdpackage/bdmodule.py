"""Keep the original birthday functions backed by BirthdayRegistry."""

from bdpackage.registry import BirthdayRegistry


def get_birthdays():
    """Map full names to birthdays using the CSV file."""
    return BirthdayRegistry().get_birthdays()


def print_birthdays():
    """Print the names whose birthdays are available."""
    registry = BirthdayRegistry()
    print(
        "Welcome to the birthday dictionary. "
        "We know the birthdays of these people:"
    )
    for name in registry.get_names():
        print(name)


def return_birthday(name):
    """Print the birthday of a person, or say when it is unknown."""
    person = BirthdayRegistry().find_person(name)
    if person is not None:
        print(person)
    else:
        print(f"Sadly, we don't have {name}'s birthday.")
