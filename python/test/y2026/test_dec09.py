import unittest

from python.src.y2026.dec09 import Dec09, SoftServe


class TestDec09(unittest.TestCase):

    def test_part_1(self):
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
        self.assertEqual(1853455, Dec09(instructions=data).part_1())

    def test_part_2(self):
        self.assertEqual(0, Dec09(instructions=[]).part_2())

    def test_print_time(self):
        data = [
            'F-7',
            '|#|',
            'L-J'
        ]
        self.assertEqual(50104, SoftServe(data).estimated_print_time())


if __name__ == '__main__':
    unittest.main()
