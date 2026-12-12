import unittest

from python.src.y2026.dec12 import Dec12


class TestDec12(unittest.TestCase):
    data = """Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##""".splitlines()

    def test_part_1(self):
        self.assertEqual(19472200, Dec12(instructions=self.data).part_1())



if __name__ == '__main__':
    unittest.main()
