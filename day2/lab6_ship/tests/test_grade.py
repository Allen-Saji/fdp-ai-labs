import unittest
from grade import grade, class_report


class TestGrade(unittest.TestCase):
    def test_middle_of_each_band(self):
        self.assertEqual(grade(90), "A")
        self.assertEqual(grade(67), "B")
        self.assertEqual(grade(55), "C")
        self.assertEqual(grade(45), "D")
        self.assertEqual(grade(20), "F")

    def test_boundaries(self):
        self.assertEqual(grade(75), "A")
        self.assertEqual(grade(60), "B")
        self.assertEqual(grade(50), "C")
        self.assertEqual(grade(40), "D")
        self.assertEqual(grade(39), "F")

    def test_out_of_range(self):
        with self.assertRaises(ValueError):
            grade(101)

    def test_class_report(self):
        self.assertEqual(class_report({"Isha": 75, "Rohan": 40}),
                         {"Isha": "A", "Rohan": "D"})


if __name__ == "__main__":
    unittest.main()
