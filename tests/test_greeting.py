import unittest

from greeting import greet


class TestGreeting(unittest.TestCase):
    def test_greet_with_normal_name(self):
        self.assertEqual(greet("Josh"), "Hello, Josh!")

    def test_greet_with_empty_name(self):
        self.assertEqual(greet(""), "Hello, World!")


if __name__ == "__main__":
    unittest.main()
