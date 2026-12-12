"""Acceptance tests for the grace marks feature.

Written from SPEC.md by the exam cell, not by whoever builds the feature.
Run them only after you (or your agent) say the feature is done:

    python ../checks/lab6_acceptance.py
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lab6_ship"))

try:
    from grade import grade, class_report, grade_with_grace, class_report_with_grace
except ImportError as e:
    sys.exit(f"Not ready: {e}. Finish the feature first.")


class TestGraceMarks(unittest.TestCase):
    def test_lifts_into_next_band_with_smallest_grace(self):
        self.assertEqual(grade_with_grace(73), ("A", 2))
        self.assertEqual(grade_with_grace(74), ("A", 1))
        self.assertEqual(grade_with_grace(58), ("B", 2))
        self.assertEqual(grade_with_grace(49), ("C", 1))
        self.assertEqual(grade_with_grace(38), ("D", 2))
        self.assertEqual(grade_with_grace(39), ("D", 1))

    def test_no_grace_when_two_marks_are_not_enough(self):
        self.assertEqual(grade_with_grace(72), ("B", 0))
        self.assertEqual(grade_with_grace(37), ("F", 0))
        self.assertEqual(grade_with_grace(0), ("F", 0))

    def test_no_grace_on_a_boundary_or_in_band_a(self):
        self.assertEqual(grade_with_grace(60), ("B", 0))
        self.assertEqual(grade_with_grace(75), ("A", 0))
        self.assertEqual(grade_with_grace(99), ("A", 0))
        self.assertEqual(grade_with_grace(100), ("A", 0))

    def test_invalid_marks_still_raise(self):
        for bad in (-1, 101):
            with self.assertRaises(ValueError):
                grade_with_grace(bad)

    def test_class_report_with_grace(self):
        self.assertEqual(
            class_report_with_grace({"Isha": 73, "Rohan": 45}),
            {"Isha": {"marks": 73, "grade": "A", "grace": 2},
             "Rohan": {"marks": 45, "grade": "D", "grace": 0}})

    def test_existing_functions_unchanged(self):
        self.assertEqual(grade(73), "B")
        self.assertEqual(class_report({"Isha": 73}), {"Isha": "B"})


if __name__ == "__main__":
    unittest.main()
