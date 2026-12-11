import functools
from collections import deque
from heapq import heappop, heappush

from python.src.common import Day, timer, Timer


class Region:
    def __init__(self, region_map):
        self.width = max(map(len, region_map))
        self.region_map = {
            (y + x * self.width): ch
            for y, row in enumerate(region_map)
            for x, ch in enumerate(row)
        }
        self.deltas = (-1, self.width, 1, -self.width)

        self.shelters = {pos for pos, ch in self.region_map.items() if ch == 'S'}
        self.robots = {pos for pos, ch in self.region_map.items() if ch == '@'}

    def move_all_to_shelter(self):
        costs = self.find_paths(from_pos=self.robots)
        return sum(costs[p] for p in self.shelters)

    def find_paths(self, from_pos: set[int]):
        q = deque[tuple[int, int]]([(p, 0) for p in from_pos])

        costs = dict.fromkeys(self.region_map, len(self.region_map))
        costs.update({p: 0 for p in from_pos})

        while q:
            pos, steps = q.popleft()
            if costs[pos] < steps:
                continue
            costs[pos] = steps

            for d in self.deltas:
                nb = pos + d
                if nb in self.region_map and self.region_map[nb] != '#':
                    q.append((nb, steps + 1))
        return costs

    def broadcast(self):
        costs = self.find_paths(from_pos=self.shelters)

        def h(_robots):
            return max(costs[p] for p in _robots)

        moves = {
            p: tuple(p + d if self.region_map.get(p + d) != '#' else p
                     for d in self.deltas)
            for p in self.region_map
        }
        q = [(0, 0, tuple(self.robots))]
        visited = set()
        while q:
            _, steps, robots = heappop(q)
            if robots in visited:
                continue
            if self.shelters.issuperset(robots):
                return -steps


            steps = 1 - steps
            visited.add(robots)
            for next_pos in zip(*(moves[r] for r in robots)):
                if next_pos not in visited:
                    heappush(q, (steps + h(next_pos), -steps, next_pos))
        return 0


class Dec10(Day, year=2026, day=10, title='Icy Expanse'):

    @staticmethod
    def parse_instructions(instructions):
        return [Region(group) for group in Day.parse_groups(instructions)]

    @timer(part=1)
    def part_1(self):
        steps = [region.move_all_to_shelter() for region in self.instructions]
        return functools.reduce(lambda x, y: x * y,
                                steps,
                                initial=1)

    @timer(part=2)
    def part_2(self):
        steps = [region.broadcast() for region in self.instructions]
        return functools.reduce(lambda x, y: x * y,
                                steps,
                                initial=1)


if __name__ == '__main__':
    with Timer('Total'):
        Dec10().run_day()
