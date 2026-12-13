import sys
from collections import deque
from itertools import zip_longest

from python.src.common import Day, timer, Timer

"""
Idea: 

1 - verify that there is only one exit per side for the mundane rooms
2 - assume that there is only one exit per side for the expanded rooms
    (it's a big assumption! revisit if it fails)
3 - calculate the shortest distances between exits within each mundane room
4 - use these distances as weights for the expanded map +1 to step between rooms
5 - It's not enough to reach the exit, we also need to leave. Add the cost to exit the last room. 
6 - return distance between L and R 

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
            1j: (self.height // 2) + (self.width - 1) * 1j,
        }

        self.deltas = {-1, 1, -1j, 1j}

        self.INF = sys.maxsize
        self.calculate_mundane_distances()

    def calculate_mundane_distances(self):

        for name in self.rooms:
            mundane = self.rooms[name]['mundane']
            costs = dict()
            for _entry in self.exits:
                for _exit in set(self.exits.keys()) - {_entry}:
                    if (_exit, _entry) in costs:
                        costs[(_entry, _exit)] = costs[(_exit, _entry)]
                    else:
                        costs[(_entry, _exit)] = self.dfs(
                            mundane, self.exits[_entry],
                            self.exits[_exit],
                        )
            self.rooms[name]['costs'] = costs

    def unfold(self, steps):

        prev_costs = {
            name: self.rooms[name]['costs']
            for name in self.rooms
        }
        for level in range(steps + 1):

            costs = dict()
            for room in self.rooms:
                costs[room] = dict()
                for _entry in self.exits:
                    # search using costs from last level
                    entry_costs = self.bfs(
                        self.rooms[room]['recursive'],
                        self.exits[_entry],
                        _entry,
                        prev_costs,
                    )
                    for _exit in self.exits:
                        if distance := entry_costs.get(_exit):
                            costs[room][(_entry, _exit)] = distance
                            # With the test data the below row was not needed.
                            # Real data crashes unless I added the reverse cost.
                            # I had no patience left to figure out why.
                            costs[room][(_exit, _entry)] = distance

            prev_costs = costs

        return prev_costs['T'][(-1j, 1j)]

    def bfs(
            self,
            room_map: dict[complex, str],
            start: complex,
            came_from: complex,
            node_costs: dict[str, dict[tuple[complex, complex], int]],
    ):

        costs = dict()

        q = deque[tuple[complex, complex, int]]([(start, came_from, 0)])

        exit_costs = dict()
        while q:
            pos, came_from, steps = q.popleft()

            if costs.get(pos, self.INF) < steps:
                continue
            costs[pos] = steps
            r = room_map[pos]

            for go_to in self.deltas - {came_from}:
                step_costs = node_costs[r].get((came_from, go_to), self.INF)
                if step_costs == self.INF:
                    continue

                next_pos = pos + go_to
                next_steps = steps + step_costs
                if pos == self.exits[go_to]:
                    exit_costs[go_to] = min(exit_costs.get(pos, self.INF), next_steps)
                if next_pos in room_map:
                    q.append((
                        next_pos, -go_to, next_steps + 1,
                    ))

        return exit_costs

    def dfs(
            self,
            room_map: dict[complex, str],
            from_pos: complex, to_pos: complex,
    ):
        q = deque[tuple[complex, int]]([(from_pos, 0)])
        visited = set()
        while q:
            pos, dist = q.popleft()
            if pos in visited:
                continue
            if pos == to_pos:
                return dist

            visited.add(pos)
            for _dir in self.deltas:
                next_pos = pos + _dir
                if room_map.get(next_pos) == '.':
                    q.appendleft((next_pos, dist + 1))
        return self.INF


class Dec12(Day, year=2026, day=12, title='Unfathomable Workshop'):

    @staticmethod
    def parse_instructions(instructions):
        g: list[list[str]] = Day.parse_groups(instructions)
        height = len(g[1])
        width = len(g[1][0])
        return {
            room[0][6]: {
                'recursive': {x * 1j + y: c
                              for y, row in enumerate(recursive) for x, c in enumerate(row)},
                'mundane': {x * 1j + y: c
                            for y, row in enumerate(mundane) for x, c in enumerate(row)},
            }
            for room, recursive, mundane, _ in
            zip_longest(g[0::4], g[1::4], g[2::4], g[3::4])
        }, height, width

    @timer(part=1)
    def part_1(self):
        ws = Workshop(*self.instructions)
        return ws.unfold(8)


if __name__ == '__main__':
    with Timer('Total'):
        Dec12().run_day()
