import sys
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
6 - Remember to add the distance needed to exit each room.
"""


class Workshop:

    def __init__(self, rooms, height, width):
        self.rooms = rooms
        self.height = height
        self.width = width

        self.exits = {
            'U': (self.width // 2),
            'D': (self.height - 1) * self.width + (self.width // 2),
            'L': (self.height // 2) * self.width,
            'R': (self.height // 2) * self.width + (self.width - 1),
        }

        self.deltas = {
            'U': -self.width,
            'D': self.width,
            'L': -1,
            'R': 1,
        }
        self.reverse = {
            'D': 'U', 'U': 'D', 'L': 'R', 'R': 'L',
        }
        self.INF = sys.maxsize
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
            # search using costs from last level

            costs = dict()
            all_paths = dict()
            for room in self.rooms:

                rec = self.recursive(room)
                costs[room] = dict()
                all_paths[room] = dict()
                for _entry in self.exits:
                    entry_costs, paths = self.bfs(
                        rec,
                        self.exits[_entry],
                        _entry,
                        prev_costs,
                    )
                    for _exit in self.exits:
                        if distance := entry_costs.get(_exit):
                            costs[room][(_entry, _exit)] = distance
                            all_paths[room][(_entry, _exit)] = paths.get(
                                self.exits[_exit],
                            )
            prev_costs = costs
            # print('Result', prev_costs['T'][('L', 'R')])

        return prev_costs['T'][('L', 'R')]

    def bfs(
        self,
        room_map: dict[int, str],
        start: int,
        came_from: str,
        node_costs: dict[str, dict[tuple[str, str], int]],
    ):

        costs = dict()

        q = deque[tuple[int, str, int, list]]([(start, came_from, 0, [])])
        paths = {}
        exit_costs = dict()
        while q:
            pos, came_from, steps, path = q.popleft()

            if costs.get(pos, self.INF) < steps:
                continue
            costs[pos] = steps
            paths[pos] = path
            r = room_map[pos]

            for go_to in set(self.deltas.keys()) - {came_from}:
                step_costs = node_costs[r].get((came_from, go_to), self.INF)
                if step_costs == self.INF:
                    continue

                next_pos = pos + self.deltas[go_to]
                next_steps = steps + step_costs
                if pos == self.exits[go_to]:
                    exit_costs[go_to] = min(exit_costs.get(pos, self.INF), next_steps)
                if next_pos in room_map:
                    q.append((
                        next_pos, self.reverse[go_to], next_steps + 1,
                        path + [(go_to, r, next_steps)],
                    ))

        return exit_costs, paths

    def dfs(
        self,
        room_map: dict[int, str], from_pos, to_pos,
    ):
        q = deque[tuple[int, int]]([(from_pos, 0)])
        visited = set()
        while q:
            pos, dist = q.popleft()
            if pos in visited:
                continue
            if pos == to_pos:
                return dist

            visited.add(pos)
            for _dir in self.deltas.values():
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
                'recursive': {x + y * width: c
                    for y, row in enumerate(recursive) for x, c in enumerate(row)},
                'mundane': {x + y * width: c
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
