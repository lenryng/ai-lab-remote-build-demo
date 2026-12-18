import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from greet import greet  # noqa: E402


class GreetTests(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("Lab"), "Hello, Lab!")
        self.assertEqual(greet(""), "Hello, world!")

    def test_long_name_rejected(self):
        with self.assertRaises(ValueError):
            greet("x" * 65)


if __name__ == "__main__":
    unittest.main()
