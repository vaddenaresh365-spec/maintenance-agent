import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from classifier import classify
from database import save
from models import Complaint


class AppTests(unittest.TestCase):
    def test_categories_and_priorities(self):
        self.assertEqual(classify("The motor is overheating and producing a burning smell."), ("Mechanical", "High"))
        self.assertEqual(classify("Sparks from the wiring"), ("Electrical", "High"))
        self.assertEqual(classify("Temperature sensor is not responding"), ("Sensor", "Medium"))
        self.assertEqual(classify("Please check the office chair"), ("Unknown", "Low"))

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            Complaint("  ", "Unknown", "Low")
        with self.assertRaises(ValueError):
            Complaint("x", "Plumbing", "Low")

    def test_database(self):
        with tempfile.TemporaryDirectory() as folder:
            db = Path(folder) / "test.db"
            self.assertEqual(save(Complaint("x", "Unknown", "Low"), "Rules", db), 1)
            with closing(sqlite3.connect(db)) as conn:
                self.assertEqual(conn.execute("SELECT COUNT(*) FROM complaints").fetchone()[0], 1)
