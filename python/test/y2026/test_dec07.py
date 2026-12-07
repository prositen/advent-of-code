import unittest

from python.src.y2026.dec07 import Dec07


class TestDec07(unittest.TestCase):
    data = [
        'A is at 10606,13707',
        'B is +17,-161 from A',
        'C is -91,+60 from D',
        'E is at 10379,13888',
        'G is +0,-0 from H',
        'SHOVEL is between F and C',
        'F is at 9960,13817',
        'D is between E and B'
    ]

    def test_part_1(self):
        self.assertEqual('10185,13797', Dec07(instructions=self.data).part_1())



if __name__ == '__main__':
    unittest.main()
