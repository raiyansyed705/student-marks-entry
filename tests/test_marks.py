import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from marks import grade, percentage, total


class MarksTests(unittest.TestCase):
    def test_total_and_percentage(self):
        student = {"maths": 92, "science": 88, "english": 85}
        self.assertEqual(total(student), 265)
        self.assertEqual(percentage(student), 88.33)

    def test_grade(self):
        self.assertEqual(grade(95), "A+")
        self.assertEqual(grade(35), "F")


if __name__ == "__main__":
    unittest.main()
