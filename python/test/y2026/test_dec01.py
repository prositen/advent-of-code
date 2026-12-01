import unittest

from python.src.y2026.dec01 import Dec01


class TestDec01(unittest.TestCase):
    data = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
""".splitlines()

    def test_part_1(self):
        self.assertEqual(186276, Dec01(instructions=self.data).part_1())

    def test_part_2(self):
        self.assertEqual(193050, Dec01(instructions=self.data).part_2())


if __name__ == '__main__':
    unittest.main()
