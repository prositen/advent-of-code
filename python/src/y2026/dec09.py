from collections import defaultdict, deque
from dataclasses import dataclass, field
from enum import Enum, StrEnum

from python.src.common import Day, timer, Timer


class Trace(Enum):
    Block = 0
    Open = 1
    Unknown = 2


class Dir(Enum):
    UP = 0
    LEFT = 1
    DOWN = 2
    RIGHT = 3

    @classmethod
    def all_except(cls, d: Dir):
        return {cls.UP, cls.DOWN, cls.RIGHT, cls.LEFT} - {d}

    def reverse(self):
        return Dir((self.value + 2) % 4)


class Pos:
    def __init__(self, y, x):
        self.y = y
        self.x = x

    def __str__(self):
        return f'({self.y}, {self.x})'

    def rel(self, direction: Dir):
        match direction:
            case Dir.UP:
                return Pos(self.y - 1, self.x)
            case Dir.DOWN:
                return Pos(self.y + 1, self.x)
            case Dir.LEFT:
                return Pos(self.y, self.x - 1)
            case Dir.RIGHT:
                return Pos(self.y, self.x + 1)

    def cost(self):
        return 1 + self.y + 1000 * self.x

    def __hash__(self):
        return hash((self.y, self.x))

    def __eq__(self, value: object, /) -> bool:
        return (value.y, value.x) == (self.y, self.x)


@dataclass(kw_only=True)
class Shape:
    cost: int
    exits: set[Dir] = field(default_factory=set)
    entries: set[Dir] = field(default_factory=set)

    def __post_init__(self):
        if not self.entries:
            self.entries = self.exits

    def move_through(self, from_dir: Dir):
        rev = from_dir.reverse()
        assert (rev in self.exits)
        return (self.exits - {rev}).pop()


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
    Tiles.UD: Shape(cost=2, exits={Dir.UP, Dir.DOWN}),
    Tiles.LR: Shape(cost=3, exits={Dir.LEFT, Dir.RIGHT}),
    Tiles.DR: Shape(cost=5, exits={Dir.DOWN, Dir.RIGHT}, entries={Dir.LEFT, Dir.UP}),
    Tiles.DL: Shape(cost=7, exits={Dir.DOWN, Dir.LEFT}, entries={Dir.RIGHT, Dir.UP}),
    Tiles.UR: Shape(cost=11, exits={Dir.UP, Dir.RIGHT}, entries={Dir.LEFT, Dir.DOWN}),
    Tiles.UL: Shape(cost=13, exits={Dir.UP, Dir.LEFT}, entries={Dir.RIGHT, Dir.DOWN}),
    Tiles.BLOCK: Shape(cost=0),
    Tiles.DAMAGE: Shape(cost=0)
}


def shape_from_exits(a, b):
    for tile, shape in SHAPES.items():
        if shape.exits == {a, b}:
            return tile
    return None


class SoftServe:
    CONNECT_FROM = {
        direction: {k
                    for k, v in SHAPES.items()
                    if direction in v.entries}
        for direction in Dir

    }

    def __init__(self, mainboard):
        self.mainboard = defaultdict(str, {
            (y, x): c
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
            Pos(*pos).cost() * SHAPES[ch].cost
            for pos, ch in self.mainboard.items()
        )

    def connect_from(self, direction: Dir, pos: Pos, additional_positions: dict | None = None):

        neighbour = self.at(pos.rel(direction), additional_positions=additional_positions)
        if neighbour == '.':
            return Trace.Unknown
        elif neighbour in self.CONNECT_FROM[direction]:
            return Trace.Open
        return Trace.Block

    def at(self, pos: Pos, additional_positions: dict | None = None):
        additional_positions = additional_positions or dict()
        yx_pos = (pos.y, pos.x)
        if rv := additional_positions.get(yx_pos, None):
            return rv
        if (pos.y, pos.x) in self.mainboard:
            return self.mainboard[yx_pos]
        return None

    def deduce(self, xy_pos, additional_positions: dict | None = None):
        pos = Pos(*xy_pos)
        up = self.connect_from(Dir.UP, pos, additional_positions)
        right = self.connect_from(Dir.RIGHT, pos, additional_positions)
        down = self.connect_from(Dir.DOWN, pos, additional_positions)
        left = self.connect_from(Dir.LEFT, pos, additional_positions)

        match up, right, down, left:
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
            print(''.join(self.mainboard[(y, x)] for x in range(self.max_col)))

    def simplify_graph(self):
        # 1: Simplify that fucking graph
        #
        # Find all damaged traces next to a partial connection
        # Follow each such connection to its other end
        # Store the ((y,x),direction) pairs.

        def follow_trace(_from, _direction):
            tile = self.at(_from)
            _prev_from = _from
            while tile != Tiles.DAMAGE:
                _direction = SHAPES[tile or ''].move_through(_direction)
                _prev_from = _from
                _from = _from.rel(_direction)
                tile = self.at(_from)

            return _prev_from, _direction.reverse()

        start_nodes = set()

        for pos in self.damaged:
            p = Pos(*pos)
            for direction in Dir.UP, Dir.RIGHT, Dir.DOWN, Dir.LEFT:
                if self.connect_from(direction, p) == Trace.Open:
                    start_nodes.add((p.rel(direction), direction))

        paths = list()
        while start_nodes:
            start, start_dir = start_nodes.pop()
            end, end_dir = follow_trace(start, start_dir)
            start_nodes.discard((end, end_dir))
            paths.append(((start, start_dir), (end, end_dir)))

        return paths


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
        paths = s.simplify_graph()
        return s.estimated_print_time()


if __name__ == '__main__':
    with Timer('Total'):
        Dec09().run_day()
