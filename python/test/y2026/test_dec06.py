import unittest

from python.src.y2026.dec06 import Dec06


class TestDec06(unittest.TestCase):
    data = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3""".splitlines()

    def test_part_1(self):
        self.assertEqual(6, Dec06(instructions=self.data).part_1())

    def test_part_2(self):
        self.assertEqual('12,22', Dec06(instructions=self.data).part_2(
            positions=[(11,20), (10,22), (12,20)], light_id=7
        ))


if __name__ == '__main__':
    unittest.main()
