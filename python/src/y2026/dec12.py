from collections import deque
from itertools import zip_longest

from python.src.common import Day, timer, Timer

"""
Idea: 

1 - verify that there is only one exit per side for the mundane rooms
2 - calculate the shortest distances between exits within each mundane room
3 - use these distances as weights for the expanded map +1 to step between rooms
4 - assume that there is only one exit per side for the expanded rooms
    (it's a big assumption! revisit if it fails)
5 - return distance between L and R 
"""


class Workshop:

    def __init__(self, rooms, height, width):
        self.rooms = rooms
        self.height = height
        self.width = width

        self.exits = {
            -1: (self.width // 2) * 1j,
            1: (self.height - 1) + (self.width // 2) * 1j,
            -1j: (self.height // 2),
            1j: (self.height // 2) + (self.width - 1) * 1j
        }

        self.calculate_mundane_distances()

    def mundane(self, room):
        return self.rooms[room]['mundane']

    def recursive(self, room):
        return self.rooms[room]['recursive']

    def calculate_mundane_distances(self):

        for name in self.rooms:
            mundane = self.mundane(name)
            costs = dict()
            for _entry in self.exits:
                for _exit in set(self.exits.keys()) - {_entry}:
                    if (_exit, _entry) in costs:
                        costs[(_entry, _exit)] = costs[(_exit, _entry)]
                    else:
                        costs[(_entry, _exit)] = dfs(mundane, self.exits[_entry],
                                                     self.exits[_exit])
            self.rooms[name]['costs'] = costs

    def unfold(self, steps):
        INF = float('inf')
        prev_costs = {
            name: self.rooms[name]['costs']
            for name in self.rooms
        }
        for level in range(steps):
            # search using costs from last level
            costs = dict()
            for room in self.rooms:
                rec = self.recursive(room)
                costs[room] = dict()
                for _entry in self.exits:
                    entry_costs = bfs(rec, self.exits[_entry], _entry, prev_costs)
                    costs[room].update({
                        (_entry, _exit): entry_costs.get(self.exits[_exit], INF)
                        for _exit in self.exits
                    })

            prev_costs = costs
            print(prev_costs['T'][(-1j, 1j)])
        return prev_costs['T'][(-1j, 1j)]


def bfs(room_map: dict[complex, str],
        start: complex,
        came_from: complex,
        node_costs: dict[str, dict[tuple[complex, complex], int]]):

    costs = dict.fromkeys(room_map, float('inf'))

    q = deque[tuple[complex, complex, int]]([(start, came_from, 0)])
    while q:
        pos, came_from, steps = q.popleft()
        if costs[pos] < steps:
            continue
        costs[pos] = steps

        r = room_map[pos]
        for go_to in {-1, 1j, 1, -1j} - {came_from}:

            if (step_costs := node_costs[r][(came_from, go_to)]) == float('inf'):
                continue

            next_pos = pos + go_to
            if next_pos in room_map:
                q.append((next_pos, -go_to, steps + step_costs + 1))

    return costs


def dfs(room_map: dict[complex, str], from_pos, to_pos):
    q = deque[tuple[complex, int]]([(from_pos, 1)])
    visited = set()
    while q:
        pos, dist = q.popleft()
        if pos in visited:
            continue
        if pos == to_pos:
            return dist

        visited.add(pos)
        for _dir in (-1, 1j, 1, -1j):
            next_pos = pos + _dir
            if room_map.get(next_pos) == '.':
                q.appendleft((next_pos, dist + 1))
    return float('inf')


def assert_rooms_exits(rooms, height, width):
    for name in rooms:
        mundane = rooms[name]['mundane']
        top = [mundane[x * 1j] == '.' for x in range(width)]
        bottom = [mundane[height - 1 + x * 1j] == '.' for x in range(width)]
        left = [mundane[y] == '.' for y in range(height)]
        right = [mundane[y + (width - 1) * 1j] == '.' for y in range(height)]

        assert (sum(left) == 1 and sum(right) == 1 and sum(top) == 1 and sum(bottom) == 1)


class Dec12(Day, year=2026, day=12, title='Unfathomable Workshop'):

    @staticmethod
    def parse_instructions(instructions):
        g: list[list[str]] = Day.parse_groups(instructions)
        return {
            room[0][6]: {
                'recursive': {y + x * 1j: c
                              for y, row in enumerate(recursive) for x, c in enumerate(row)},
                'mundane': {y + x * 1j: c
                            for y, row in enumerate(mundane) for x, c in enumerate(row)}
            }
            for room, recursive, mundane, _ in zip_longest(g[0::4], g[1::4], g[2::4], g[3::4])
        }, len(g[1]), len(g[1][0])

    @timer(part=1)
    def part_1(self):
        assert_rooms_exits(*self.instructions)
        ws = Workshop(*self.instructions)
        return ws.unfold(8)


if __name__ == '__main__':
    with Timer('Total'):
        Dec12().run_day()
