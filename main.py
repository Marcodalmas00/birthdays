#!/usr/bin/env python3
"""Look up a birthday by first and last name."""

import argparse

from bdpackage.registry import CSV_PATH, BirthdayRegistry


def main():
    """Parse a name and print its birthday when available."""
    registry = BirthdayRegistry.from_csv(CSV_PATH)
    names = registry.get_names()
    firstnames = list(dict.fromkeys(name.split(" ", 1)[0] for name in names))
    lastnames = list(dict.fromkeys(name.split(" ", 1)[1] for name in names))

    parser = argparse.ArgumentParser(
        description="Find the birthday of a person."
    )
    parser.add_argument(
        "--firstname",
        required=True,
        choices=firstnames,
        help="Provide the first name (e.g., --firstname Albert)",
    )
    parser.add_argument(
        "--lastname",
        required=True,
        choices=lastnames,
        help="Provide the last name (e.g., --lastname Einstein)",
    )

    args = parser.parse_args()
    name = f"{args.firstname} {args.lastname}"
    person = registry.find_person(name)
    if person is not None:
        print(person)
    else:
        print(f"Sadly, we don't have {name}'s birthday.")


if __name__ == "__main__":
    main()
