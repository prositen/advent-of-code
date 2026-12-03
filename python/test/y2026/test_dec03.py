import unittest

from python.src.y2026.dec03 import Dec03


class TestDec03(unittest.TestCase):

    def test_part_1(self):
        cases = (
            ('#...#\n.....\n.....\n.....\n#...#'.splitlines(), 1),
            ('.#..#\n.....\n.....\n.#..#\n.....'.splitlines(), 1),
            ('.....\n.....\n.##..\n.##..\n.....'.splitlines(), 1),
            ('#.###\n.##.#\n##.##\n.#.#.\n.##.#'.splitlines(), 1),
            ('#..#\n.##.\n.##.\n#..#'.splitlines(), 2),
            ('#...#\n.....\n..#.#\n.....\n#.#.#'.splitlines(), 2),
            ('#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#'.splitlines(), 2),
            ('.##..\n.##.#\n.....\n#.##.\n..##.'.splitlines(), 2),
            ('#.#.#\n.....\n#.#.#\n.....\n#.#.#'.splitlines(), 5),
            ('#####\n#####\n#####\n#####\n#####'.splitlines(), 30)
        )
        for _map, squares in cases:
            self.assertEqual(squares, Dec03(instructions=_map).part_1())

    def test_part_2(self):
        cases = (
            ('#...#\n.....\n.....\n.....\n#...#'.splitlines(), 1),
            ('.#...\n....#\n.....\n#....\n...#.'.splitlines(), 1),
            ('..#..\n.....\n#...#\n.....\n..#..'.splitlines(), 1),
            ('....#..\n.......\n#......\n.......\n......#\n.......\n..#....'.splitlines(), 1),
            ('#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#'.splitlines(), 6),
            ('..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..'.splitlines(), 6),
            ('#.###\n.##.#\n##.##\n.#.#.\n.##.#'.splitlines(), 5),
            ('#######\n#######\n#######\n#######\n#######\n#######\n#######'.splitlines(), 196)
        )
        for _map, squares in cases:
            self.assertEqual(squares, Dec03(instructions=_map).part_2())


if __name__ == '__main__':
    unittest.main()
