import unittest

from python.src.y2026.dec08 import Dec08


class TestDec08(unittest.TestCase):
    data = [
        "Seed: abcde",
        "Password start: 60",
        "Password length: 8"
    ]

    def test_part_1(self):
        self.assertEqual('dceacbed', Dec08(instructions=self.data).part_1())

    def test_part_2(self):
        self.assertEqual('edebcaac', Dec08(instructions=self.data).part_2())


if __name__ == '__main__':
    unittest.main()
