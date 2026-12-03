from python.src.common import Day, timer, Timer


class Forest:
    def __init__(self, forest_map: list[str]):

        self.trees: set[tuple[int, int]] = {
            (y, x)
            for y, line in enumerate(forest_map)
            for x, char in enumerate(line)
            if char == '#'
        }

    def count_squares_for_tree(self, tree: tuple[int, int], rotate=False):
        self.trees.remove(tree)
        count = 0
        for upper_right in self.trees:
            if upper_right[0] != tree[0] and not rotate:
                continue

            delta_x = upper_right[1] - tree[1]
            delta_y = upper_right[0] - tree[0]
            lower_left = (tree[0] + delta_x, tree[1] - delta_y)
            if lower_left not in self.trees:
                continue
            lower_right = (lower_left[0] + delta_y, lower_left[1] + delta_x)
            if lower_right in self.trees:
                count += 1

        return count

    def count(self, rotate=False):
        return sum(self.count_squares_for_tree(tree, rotate)
                   for tree in sorted(self.trees))


class Dec03(Day, year=2026, day=3, title='Foggy Forest'):

    @timer(part=1)
    def part_1(self):
        return Forest(self.instructions).count()

    @timer(part=2)
    def part_2(self):
        return Forest(self.instructions).count(rotate=True)


if __name__ == '__main__':
    with Timer('Total'):
        Dec03().run_day()
