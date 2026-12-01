import functools
from collections import Counter
from operator import mul

from python.src.common import Day, timer, Timer


class Dec01(Day, year=2026, day=1, title='Dusty Shed'):

    @staticmethod
    def parse_instructions(instructions):
        return [c[0] for c in Counter(Day.parse_int_lines(instructions)).most_common()]

    @timer(part=1)
    def part_1(self):
        most_common = self.instructions[:3]
        return functools.reduce(mul, most_common, 1)

    @timer(part=2)
    def part_2(self):
        least_common = self.instructions[-3:]
        return functools.reduce(mul, least_common, 1)


if __name__ == '__main__':
    with Timer('Total'):
        Dec01().run_day()
