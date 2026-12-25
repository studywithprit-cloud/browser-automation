import unittest
from main import browser_automation


class SearchTests(unittest.TestCase):
    def test_search(self):
        for query, expected in [(" MOON ", "The Moonstone, Moonlight"),
                                ("unknown", "No matches"), (" ", "Enter a title")]:
            with self.subTest(query=query):
                self.assertEqual(browser_automation(query), expected)
