"""Unit tests for the regex parser and SQLite deduplication.

Run with:  python -m unittest discover -s tests -v
"""

import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import database
from parser import KPSCParser

SAMPLE = """
RECRUITMENT OF ASSISTANT ENGINEER.
Total Posts: 42
Salary: ₹43,100 - ₹83,900
Applications open 01-02-2027 and close 02-03-2027.
Must be a holder of a degree in Engineering.
"""


class TestKPSCParser(unittest.TestCase):
    def setUp(self):
        self.result = KPSCParser(SAMPLE).parse()

    def test_vacancies(self):
        self.assertEqual(self.result["Vacancies"], "42")

    def test_dates(self):
        self.assertEqual(self.result["Start Date"], "01-02-2027")
        self.assertEqual(self.result["Last Date"], "02-03-2027")

    def test_salary_found(self):
        self.assertIn("43,100", self.result["Salary"])

    def test_qualification_found(self):
        self.assertIn("Engineering", self.result["Qualification"])


class TestDatabaseDeduplication(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        database.DATA_FOLDER = self.tmp.name
        database.DATABASE = os.path.join(self.tmp.name, "notifications.db")
        database.create_database()

    def tearDown(self):
        self.tmp.cleanup()

    def test_new_notification_is_saved_once(self):
        link = "https://kpsc.kar.nic.in/example.pdf"
        self.assertFalse(database.notification_exists(link))
        database.save_notification("Example Post", link)
        self.assertTrue(database.notification_exists(link))
        # Saving again must not raise (INSERT OR IGNORE).
        database.save_notification("Example Post", link)
        self.assertTrue(database.notification_exists(link))


if __name__ == "__main__":
    unittest.main()
