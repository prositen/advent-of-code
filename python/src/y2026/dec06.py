from collections import defaultdict

from python.src.common import Day, timer, Timer


class LightGrid:

    def __init__(self, lights: dict[str, list]):
        self.lights = defaultdict[int, list[int]](list)
        self.side_length = 0
        self.grid = list()
        self.setup_lights(lights)

    def setup_lights(self, lights):
        for light_id, connected in lights:
            for c in connected:
                self.lights[light_id].append(c)
                self.lights[c].append(light_id)

    def unfold(self):
        corners = set()
        sides = set()
        middle = set()
        for light, connected in self.lights.items():
            match len(connected):
                case 2:
                    corners.add(light)
                case 3:
                    sides.add(light)
                case 4:
                    middle.add(light)

        # first row
        start = corners.pop()
        allowed = sides
        end = corners
        visited = set()
        grid = list()
        self.side_length = 2 + len(sides) // 4
        for n in range(self.side_length - 1):
            r = self.unfold_row(start, allowed, end)
            visited.update(r)
            sides -= set(r)
            corners -= set(r)
            grid.append(r)
            allowed = {
                light for light, connected in self.lights.items()
                if light not in visited and any(c in r for c in connected)
            }
            for start in self.lights[r[0]]:
                if start not in visited:
                    break
            for next_end in self.lights[r[-1]]:
                if next_end not in visited:
                    end = {next_end}
                    break

        r = self.unfold_row(start, sides, end)
        grid.append(r)
        self.grid = grid

    def unfold_row(self, pos, middle, end: set[int]):
        row = []
        while pos not in end:
            row.append(pos)
            for next_pos in self.lights[pos]:
                if next_pos in row:
                    continue
                if next_pos in middle | end:
                    pos = next_pos
        return row + [pos]

    def middle_light(self):
        if not self.side_length:
            self.unfold()
        return self.grid[self.side_length // 2][self.side_length // 2]

    def reposition(self, positions, light_id):

        def reverse(g):
            return {
                light: (y, x)
                for (y, x), light in g.items()
            }

        def transpose(g):
            one = reverse(g)[1]
            one_pos = positions[0]
            dx, dy = one_pos[0] - one[0], one_pos[1] - one[1]
            return {
                (x + dx, y + dy): light
                for (x, y), light in g.items()
            }

        def mirror():
            return {
                (-x, y): light
                for (x, y), light in grid.items()
            }

        def rotate():
            return {
                (-y, x): light
                for (x, y), light in grid.items()
            }

        if not self.side_length:
            self.unfold()

        grid = {
            (x, y): light
            for y, row in enumerate(self.grid)
            for x, light in enumerate(row)
        }

        for _ in range(2):
            for _ in range(4):
                g = transpose(grid)
                r = reverse(g)
                if r[1] == positions[0] and r[2] == positions[1] and r[3] == positions[2]:
                    return f'{r[light_id][0]},{r[light_id][1]}'
                grid = rotate()
            grid = mirror()

        return None


class Dec06(Day, year=2026, day=6):

    @staticmethod
    def parse_instructions(instructions):
        lights = list()
        for instruction in instructions:
            my_id, connected = instruction.split('-', maxsplit=1)
            connected = list(map(int, connected.split(',')))
            lights.append((int(my_id), connected))
        return lights

    @timer(part=1)
    def part_1(self):
        lg = LightGrid(self.instructions)
        return lg.middle_light()

    @timer(part=2)
    def part_2(self, positions=None, light_id=2026):
        if positions is None:
            positions = [(47, 30), (29, 59), (56, 35)]

        lg = LightGrid(self.instructions)
        return lg.reposition(positions, light_id)


if __name__ == '__main__':
    with Timer('Total'):
        Dec06().run_day()
