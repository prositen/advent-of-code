from collections import defaultdict, deque
from dataclasses import dataclass, field
from enum import Enum, StrEnum

from python.src.common import Day, timer, Timer


class Trace(Enum):
    Block = 0
    Open = 1
    Unknown = 2


UP = -1
LEFT = -1j
DOWN = 1
RIGHT = 1j


@dataclass(kw_only=True)
class Shape:
    cost: int
    exits: set[complex] = field(default_factory=set)
    entries: set[complex] = field(default_factory=set)

    def __post_init__(self):
        if not self.entries:
            self.entries = self.exits

    def move_through(self, from_dir: complex):
        return (self.exits - {-from_dir}).pop()


class Tiles(StrEnum):
    UD = '|'
    UL = 'J'
    UR = 'L'
    LR = '-'
    DR = 'F'
    DL = '7'
    BLOCK = '#'
    DAMAGE = '.'


SHAPES: dict[str, Shape] = {
    Tiles.UD: Shape(cost=2, exits={UP, DOWN}),
    Tiles.LR: Shape(cost=3, exits={LEFT, RIGHT}),
    Tiles.DR: Shape(cost=5, exits={DOWN, RIGHT}, entries={LEFT, UP}),
    Tiles.DL: Shape(cost=7, exits={DOWN, LEFT}, entries={RIGHT, UP}),
    Tiles.UR: Shape(cost=11, exits={UP, RIGHT}, entries={LEFT, DOWN}),
    Tiles.UL: Shape(cost=13, exits={UP, LEFT}, entries={RIGHT, DOWN}),
    Tiles.BLOCK: Shape(cost=0),
    Tiles.DAMAGE: Shape(cost=0)
}


class SoftServe:
    CONNECT_FROM = {
        direction: {k
                    for k, v in SHAPES.items()
                    if direction in v.entries}
        for direction in {UP, DOWN, RIGHT, LEFT}

    }

    def __init__(self, mainboard):
        self.mainboard = defaultdict(str, {
            (y + x * 1j): c
            for y, row in enumerate(mainboard)
            for x, c in enumerate(row)
        })
        self.damaged = {
            c for c, tile in self.mainboard.items() if tile == Tiles.DAMAGE
        }
        self.max_row = len(mainboard)
        self.max_col = len(mainboard[0])

    def estimated_print_time(self):
        return sum(
            (1 + pos.real + 1000 * pos.imag) * SHAPES[ch].cost
            for pos, ch in self.mainboard.items()
        )

    def connect_from(self, direction: complex, pos: complex):

        neighbour = self.mainboard.get(pos + direction)
        if neighbour == '.':
            return Trace.Unknown
        elif neighbour in self.CONNECT_FROM[direction]:
            return Trace.Open
        return Trace.Block

    def deduce(self, pos: complex, avoid: complex | None = None):
        nbs = (self.connect_from(UP, pos),
               self.connect_from(RIGHT, pos),
               self.connect_from(DOWN, pos),
               self.connect_from(LEFT, pos))
        match nbs:
            case ((Trace.Open, _, _, Trace.Open) | (_, Trace.Block, Trace.Block, _)):
                return Tiles.UL
            case ((Trace.Open, _, Trace.Open, _) | (_, Trace.Block, _, Trace.Block)):
                return Tiles.UD
            case ((Trace.Open, Trace.Open, _, _) | (_, _, Trace.Block, Trace.Block)):
                return Tiles.UR
            case ((_, _, Trace.Open, Trace.Open) | (Trace.Block, Trace.Block, _, _)):
                return Tiles.DL
            case ((_, Trace.Open, _, Trace.Open) | (Trace.Block, _, Trace.Block, _)):
                return Tiles.LR
            case ((_, Trace.Open, Trace.Open, _) | (Trace.Block, _, _, Trace.Block)):
                return Tiles.DR

        if avoid and sum(n.value for n in nbs) == 5:
            return self.prevent_small_loop(pos, avoid, nbs)

        return None

    @staticmethod
    def prevent_small_loop(pos: complex, avoid: complex, nbs: tuple[Trace, Trace, Trace, Trace]):
        """
        Well isn't this a delight.

        We know that 'pos' is next to a path of connected traces.
        We know that 'avoid' is next to the other end of that same path.
        We also know that 'pos' is next to two damaged traces and one block.

        Find out if one of those damaged traces is next to the end path - if
        so, return the other one: It's the only way to go that wouldn't form a
        tiny illegal loop.

        If not, we still don't know where to go. Return None and hope for better luch
        later on.

        :param pos: Find a tile for this pos
        :param avoid: that shouldn't connect to this pos
        :param nbs: neighbor trace states
        :return: tile or none
        """
        up, right, down, left = nbs
        unknowns = (Trace.Unknown, Trace.Unknown)
        avoid_right = ((pos + RIGHT) == avoid)
        avoid_left = ((pos + LEFT) == avoid)
        avoid_up = ((pos + UP) == avoid)
        avoid_down = ((pos + DOWN) == avoid)

        if up == Trace.Open:
            if (right, down) == unknowns:
                if avoid_right:
                    return Tiles.UD
                elif avoid_down:
                    return Tiles.UR
            elif (right, left) == unknowns:
                if avoid_right:
                    return Tiles.UL
                elif avoid_left:
                    return Tiles.UR
            elif (left, down) == unknowns:
                if avoid_down:
                    return Tiles.UL
                elif avoid_left:
                    return Tiles.UD

        elif right == Trace.Open:
            if (up, down) == unknowns:
                if avoid_up:
                    return Tiles.DR
                elif avoid_down:
                    return Tiles.UR
            elif (up, left) == unknowns:
                if avoid_up:
                    return Tiles.LR
                elif avoid_left:
                    return Tiles.UR
            elif (down, left) == unknowns:
                if avoid_down:
                    return Tiles.LR
                elif avoid_left:
                    return Tiles.DR

        elif down == Trace.Open:
            if (up, right) == unknowns:
                if avoid_up:
                    return Tiles.DR
                elif avoid_right:
                    return Tiles.UD
            elif (up, left) == unknowns:
                if avoid_up:
                    return Tiles.DL
                elif avoid_left:
                    return Tiles.UD
            elif (right, left) == unknowns:
                if avoid_right:
                    return Tiles.DL
                elif avoid_left:
                    return Tiles.DR

        elif left == Trace.Open:
            if (up, right) == unknowns:
                if avoid_up:
                    return Tiles.LR
                elif avoid_right:
                    return Tiles.UL
            elif (up, down) == unknowns:
                if avoid_up:
                    return Tiles.DL
                elif avoid_down:
                    return Tiles.UL
            elif (right, down) == unknowns:
                if avoid_down:
                    return Tiles.LR
                elif avoid_right:
                    return Tiles.DL

        return None

    def deduce_traces(self):
        changed = True

        while changed:
            remove = list()
            for pos in self.damaged:
                if new_tile := self.deduce(pos):
                    remove.append(pos)
                    self.mainboard[pos] = new_tile
            changed = bool(remove)
            self.damaged.difference_update(remove)

    def print(self):
        for y in range(self.max_row):
            print(''.join(self.mainboard[(y + x * 1j)] for x in range(self.max_col)))

    def find_long_paths(self):
        # Possible improvement:
        # Don't throw away previously found paths, extend and/or join them instead.
        # I'm tired of this code now so that'll have to wait.
        def follow_trace(_from, _direction):
            tile = self.mainboard.get(_from)
            _prev_from = _from
            while tile != Tiles.DAMAGE:
                _direction = SHAPES[tile].move_through(_direction)
                _prev_from, _from = _from, _from + _direction
                tile = self.mainboard.get(_from)

            return _prev_from, -_direction

        start_nodes = set()

        for pos in self.damaged:
            for direction in UP, RIGHT, DOWN, LEFT:
                if self.connect_from(direction, pos) == Trace.Open:
                    start_nodes.add((pos + direction, direction))

        paths = dict()
        while start_nodes:
            start, start_dir = start_nodes.pop()
            end, end_dir = follow_trace(start, start_dir)
            start_nodes.discard((end, end_dir))
            paths[(start, -start_dir)] = (end, -end_dir)
            paths[(end, -end_dir)] = (start, -start_dir)

        return paths

    def connect_the_loop(self):
        def find_candidates():
            _paths = self.find_long_paths()
            return [
                (_s, _e)
                for _s, _e in _paths.items()
                if abs(sum(_s) - sum(_e)) == 1.0
            ]

        q = find_candidates()
        while q:
            start, end = q.pop()
            search = sum(start)
            if tile := self.deduce(search, sum(end)):
                self.mainboard[search] = tile
                self.damaged.discard(search)
                self.deduce_traces()
                if not self.damaged:
                    return

                q = find_candidates()


class Dec09(Day, year=2026, day=9, title='Peaceful Parlor'):

    @timer(part=1)
    def part_1(self):
        s = SoftServe(self.instructions)
        s.deduce_traces()
        return s.estimated_print_time()

    @timer(part=2)
    def part_2(self):
        s = SoftServe(self.instructions)
        s.deduce_traces()
        s.connect_the_loop()
        return s.estimated_print_time()


if __name__ == '__main__':
    with Timer('Total'):
        Dec09().run_day()
