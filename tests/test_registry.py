import os
import unittest

from bdpackage.registry import BirthdayRegistry, Person, VIPContact


class TestRegistryModule(unittest.TestCase):
    def setUp(self):
        self.csv_path = "test_birthdays_temp.csv"

        with open(self.csv_path, "w", encoding="utf-8") as csv_file:
            csv_file.write(
                "Name,Birthday,Notes\n"
                "Albert Einstein,03/14/1879,\n"
                "Tim Berners-Lee,06/08/1955,Inventor of the WWW\n"
                "Ada Lovelace,02/30/1815,\n"
                "Einstein,03/14/1879,\n"
                "A B,01/01/2000,\n"
            )

    def tearDown(self):
        if os.path.exists(self.csv_path):
            os.remove(self.csv_path)

    def test_smoke_person_and_vip(self):
        person = Person("Edsger Dijkstra", "11/05/1930")
        vip = VIPContact("Tim Berners-Lee", "06/08/1955", "Inventor of the WWW")

        self.assertEqual(person.get_name(), "Edsger Dijkstra")
        self.assertEqual(person.get_birthday(), "11/05/1930")
        self.assertEqual(
            str(person), "Edsger Dijkstra's birthday is 11/05/1930."
        )

        self.assertEqual(vip.get_name(), "Tim Berners-Lee")
        self.assertEqual(vip.get_birthday(), "06/08/1955")
        self.assertEqual(vip.get_notes(), "Inventor of the WWW")
        self.assertEqual(
            str(vip),
            "Tim Berners-Lee's birthday is 06/08/1955. "
            "| Notes: Inventor of the WWW",
        )

    def test_static_validation_methods(self):
        self.assertTrue(BirthdayRegistry.validate_name(" Albert Einstein "))
        self.assertFalse(BirthdayRegistry.validate_name("Albert"))
        self.assertFalse(BirthdayRegistry.validate_name("A B"))
        self.assertFalse(BirthdayRegistry.validate_name(None))

        self.assertTrue(BirthdayRegistry.validate_date("03/14/1879"))
        self.assertFalse(BirthdayRegistry.validate_date("14-03-1879"))
        self.assertFalse(BirthdayRegistry.validate_date("02/30/1815"))

    def test_csv_loading(self):
        registry = BirthdayRegistry.from_csv(self.csv_path)
        self.assertEqual(len(registry.contacts), 2)

        person = registry.contacts[0]
        self.assertIs(type(person), Person)
        self.assertEqual(person.get_name(), "Albert Einstein")
        self.assertEqual(person.get_birthday(), "03/14/1879")

        vip = registry.contacts[1]
        self.assertIsInstance(vip, VIPContact)
        self.assertEqual(vip.get_name(), "Tim Berners-Lee")
        self.assertEqual(vip.get_birthday(), "06/08/1955")
        self.assertEqual(vip.get_notes(), "Inventor of the WWW")