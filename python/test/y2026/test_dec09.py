import unittest

from python.src.y2026.dec09 import Dec09, SoftServe


class TestDec09(unittest.TestCase):
    data = [
        "..........",
        ".|.F..|...",
        "..|....-..",
        "...L.F-..J",
        "L...#...-.",
        ".....-...|",
        "..7#L..|..",
        "|.........",
        "..||..-.-.",
        ".........."
    ]
    def test_part_1(self):

        self.assertEqual(1853455, Dec09(instructions=self.data).part_1())

    def test_part_2(self):
        self.assertEqual(2663193, Dec09(instructions=self.data).part_2())

    def test_print_time(self):
        data = [
            'F-7',
            '|#|',
            'L-J'
        ]
        self.assertEqual(50104, SoftServe(data).estimated_print_time())


if __name__ == '__main__':
    unittest.main()
