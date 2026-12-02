import unittest

from python.src.y2026.dec02 import Dec02


class TestDec02(unittest.TestCase):

    def test_part_1(self):
        cases = (
            (['obbvb'], 16),
            (['roygbv'], 11),
            (['vbgyor'], 30),
            (['vvvvvv'], 35)
        )
        for program, expected in cases:
            self.assertEqual(expected, Dec02(instructions=program).part_1())

    def test_part_2(self):
        cases = (
            (['vrvbvg'], 33),
            (['groovyyoyo'], 55),
            (['roygbvroygbvroygbv'], 103)
        )
        for program, expected in cases:
            self.assertEqual(expected, Dec02(instructions=program).part_2())


if __name__ == '__main__':
    unittest.main()
