from collections import Counter

from python.src.common import Day, timer, Timer


class WaypointRobot:
    PATTERN = 'roygbv'

    def __init__(self, program, rearrange=False):
        self.program = program
        if rearrange:
            longest_path = self.PATTERN[0] + self.PATTERN[-1:0:-1]
            self.program = sorted(self.program,
                                  key=lambda cc: longest_path.index(cc))

    def move(self):
        position = 0
        for waypoint in self.program:
            index = position % len(self.PATTERN) + 1
            position += (self.PATTERN[index::] + self.PATTERN).index(waypoint) + 1

        return position


class Dec02(Day, year=2026, day=2, title='Fulminating Farmland'):

    @staticmethod
    def parse_instructions(instructions):
        return instructions[0]

    @timer(part=1)
    def part_1(self):
        return WaypointRobot(self.instructions).move()

    @timer(part=2)
    def part_2(self):
        return WaypointRobot(self.instructions, rearrange=True).move()


if __name__ == '__main__':
    with Timer('Total'):
        Dec02().run_day()
