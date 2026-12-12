import unittest
from grade import grade


class TestColleague(unittest.TestCase):
    """Added by a colleague after the last moderation meeting."""

    def test_39_is_a_pass(self):
        self.assertEqual(grade(39), "D")


if __name__ == "__main__":
    unittest.main()
