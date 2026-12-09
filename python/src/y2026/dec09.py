from collections import defaultdict
from enum import Enum

from python.src.common import Day, timer, Timer


class Connection(Enum):
    Denied = 0
    Allowed = 1
    Any = 2


class SoftServe:

    def __init__(self, mainboard):
        self.mainboard = defaultdict(str, {
            (y, x): c
            for y, row in enumerate(mainboard)
            for x, c in enumerate(row)
        })
        self.max_row = len(mainboard)
        self.max_col = len(mainboard[0])

    TRACE_COST = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
        '#': 0,
        '.': 0
    }

    def estimated_print_time(self):
        return sum(
            (1 + y + 1000 * x) * self.TRACE_COST[ch]
            for (y, x), ch in self.mainboard.items()
        )

    def connect_from(self, direction, pos):
        y, x = pos
        check_pos = (y, x)
        matching = {'.'}
        match direction:
            case 'left':
                check_pos = (y, x - 1)
                matching = {'-', 'F', 'L'}
            case 'right':
                check_pos = (y, x + 1)
                matching = {'-', '7', 'J'}
            case 'up':
                check_pos = (y - 1, x)
                matching = {'|', '7', 'F'}
            case 'down':
                check_pos = (y + 1, x)
                matching = {'|', 'J', 'L'}

        neighbour = self.mainboard[check_pos]
        if not neighbour:  # Outside grid
            return Connection.Denied
        elif neighbour == '.':
            return Connection.Any
        else:
            if neighbour in matching:
                return Connection.Allowed
            else:
                return Connection.Denied

    def deduce(self, pos):
        up = self.connect_from('up', pos)
        right = self.connect_from('right', pos)
        down = self.connect_from('down', pos)
        left = self.connect_from('left', pos)

        match up, right, down, left:
            case ((Connection.Allowed, _, _, Connection.Allowed)
                  | (_, Connection.Denied, Connection.Denied, _)):
                return 'J'
            case ((Connection.Allowed, _, Connection.Allowed, _)
                  | (_, Connection.Denied, _, Connection.Denied)):

                return '|'
            case ((Connection.Allowed, Connection.Allowed, _, _)
                  | (_, _, Connection.Denied, Connection.Denied)):
                return 'L'
            case ((_, _, Connection.Allowed, Connection.Allowed)
                  | (Connection.Denied, Connection.Denied, _, _)):
                return '7'
            case ((_, Connection.Allowed, _, Connection.Allowed)
                  | (Connection.Denied, _, Connection.Denied, _)):
                return '-'
            case ((_, Connection.Allowed, Connection.Allowed, _)
                  | (Connection.Denied, _, _, Connection.Denied)):
                return 'F'
        return None

    def deduce_traces(self):
        changed = True
        while changed:
            changed = False
            new_mainboard = defaultdict[tuple[int, int], str](str)
            for pos, trace in list(self.mainboard.items()):
                if trace == '.' and (new_trace := self.deduce(pos)):
                    changed = True
                    new_mainboard[pos] = new_trace
                else:
                    new_mainboard[pos] = trace
            self.mainboard = new_mainboard

        return self.estimated_print_time()

    def print(self):
        for y in range(self.max_row):
            print(''.join(self.mainboard[(y, x)] for x in range(self.max_col)))


class Dec09(Day, year=2026, day=9, title='Peaceful Parlor'):

    @timer(part=1)
    def part_1(self):
        softserve = SoftServe(self.instructions)
        return SoftServe(self.instructions).deduce_traces()
        return cost

    @timer(part=2)
    def part_2(self):
        return 0


if __name__ == '__main__':
    with Timer('Total'):
        Dec09().run_day()
