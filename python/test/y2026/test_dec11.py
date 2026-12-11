import unittest

from python.src.y2026.dec11 import Dec11


class TestDec11(unittest.TestCase):
    data = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359""".splitlines()

    def test_part_1(self):
        self.assertEqual(3545, Dec11(instructions=self.data).part_1())

    def test_part_2(self):
        self.assertEqual(40, Dec11(instructions=self.data).part_2())


if __name__ == '__main__':
    unittest.main()
