import unittest
from main import search_many


class Batch(unittest.TestCase):
    def test_order_and_reset(self):
        self.assertEqual(search_many(['odyssey', ' ', 'xyz', 'moon']),
                         ['The Odyssey', 'Enter a title', 'No matches', 'The Moonstone, Moonlight'])
