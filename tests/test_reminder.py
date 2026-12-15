import os
import tempfile
import unittest
from datetime import date, timedelta

from plant_reminder.cli import main
from plant_reminder.models import Plant
from plant_reminder.scheduler import due_tasks, describe
from plant_reminder.storage import PlantStore


class TestPlant(unittest.TestCase):
    def test_new_plant_is_due_today(self):
        self.assertEqual(Plant("Fern", 2).next_watering(), date.today())

    def test_next_watering_after_watering(self):
        p = Plant("Fern", 3)
        p.water(date(2026, 12, 1))
        self.assertEqual(p.next_watering(), date(2026, 12, 4))
        self.assertEqual(p.history[-1]["action"], "watered")

    def test_invalid_interval(self):
        with self.assertRaises(ValueError):
            Plant("Cactus", 0)

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            Plant("  ", 3)


class TestScheduler(unittest.TestCase):
    def test_overdue_sorted_first(self):
        today = date(2026, 12, 10)
        a, b = Plant("A", 2, 100), Plant("B", 2, 100)
        a.water(today - timedelta(days=3)); a.fertilize(today)
        b.water(today - timedelta(days=6)); b.fertilize(today)
        tasks = due_tasks([a, b], today)
        self.assertEqual(tasks[0], ("B", "water", 4))
        self.assertEqual(tasks[1], ("A", "water", 1))

    def test_not_due(self):
        today = date(2026, 12, 10)
        p = Plant("Snake Plant", 14, 60)
        p.water(today); p.fertilize(today)
        self.assertEqual(due_tasks([p], today), [])

    def test_describe(self):
        self.assertEqual(describe(0), "due today")
        self.assertEqual(describe(1), "OVERDUE by 1 day")


class TestStorageAndCli(unittest.TestCase):
    def setUp(self):
        fd, self.path = tempfile.mkstemp(suffix=".json")
        os.close(fd); os.remove(self.path)

    def tearDown(self):
        if os.path.exists(self.path):
            os.remove(self.path)

    def test_persistence_roundtrip(self):
        s = PlantStore(self.path)
        s.add(Plant("Tulsi", 1, 15, "Window"))
        s.get("tulsi").water(date(2026, 12, 9)); s.save()
        s2 = PlantStore(self.path)
        self.assertEqual(s2.get("Tulsi").last_watered, "2026-12-09")

    def test_duplicate_rejected(self):
        s = PlantStore(self.path)
        s.add(Plant("Rose", 2))
        with self.assertRaises(ValueError):
            s.add(Plant("rose", 2))

    def test_cli_flow(self):
        s = PlantStore(self.path)
        self.assertEqual(main(["add", "Aloe", "--water", "7"], s), 0)
        self.assertEqual(main(["water", "Aloe"], s), 0)
        self.assertEqual(main(["water", "Unknown"], s), 1)
        self.assertEqual(main(["remove", "Aloe"], s), 0)
        self.assertEqual(s.all(), [])


if __name__ == "__main__":
    unittest.main()
