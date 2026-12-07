import functools

import z3

from python.src.common import Day, timer, Timer


class Location:
    def __init__(self, instructions):
        self.instructions = instructions

    def find(self, name):
        rules = {
            n: (command, args) for n, command, args in self.instructions
        }

        @functools.cache
        def lookup(_name):
            command, args = rules[_name]
            match command:
                case 'from':
                    return lookup(args[0]) + args[1]
                case 'between':
                    return (lookup(args[0]) + lookup(args[1])) / 2
                case 'at' | _:
                    return args

        result = lookup(name)

        return f'{int(result.real)},{int(result.imag)}'

    def solve(self, solve_for):

        locations = dict()

        def get_location(n):
            if n not in locations:
                locations[n] = (z3.Real(f'{n}_x'), z3.Real(f'{n}_y'))
            return locations[n]

        solver = z3.Solver()
        for name, command, args in self.instructions:
            target_node = get_location(name)
            match command:
                case 'at':  # A is at x,y
                    solver.add(target_node[0] == args.real)
                    solver.add(target_node[1] == args.imag)

                case 'from':  # B is +x,-y from A
                    from_node = get_location(args[0])
                    solver.add(target_node[0] == (from_node[0] + args[1].real))
                    solver.add(target_node[1] == (from_node[1] + args[1].imag))

                case 'between': # C is between A and B
                    bt_start = get_location(args[0])
                    bt_end = get_location(args[1])

                    solver.add(target_node[0] == (bt_start[0] + bt_end[0]) / 2)
                    solver.add(target_node[1] == (bt_start[1] + bt_end[1]) / 2)

        assert solver.check() == z3.sat

        model = solver.model()

        x = get_location(solve_for)
        result = (model.evaluate(x[0]), model.evaluate(x[1]))
        return f'{result[0]},{result[1]}'


class Dec07(Day, year=2026, day=7, title='Lava Flow'):

    @staticmethod
    def parse_instructions(instructions):
        locations = []
        for instruction in instructions:
            words = instruction.split(' ')
            if 'at' in instruction:  # A is at X,Y
                (x, y) = words[3].split(',')
                locations.append((words[0], 'at', (int(x) + int(y) * 1j)))
            elif 'from' in instruction:  # B is +x,-y from A
                (x, y) = words[2].split(',')
                locations.append((words[0], 'from', (words[4], int(x) + int(y) * 1j)))
            elif 'between' in instruction:  # C is between A and B
                locations.append((words[0], 'between', (words[3], words[5])))
        return locations

    @timer(part=1)
    def part_1(self):
        return Location(self.instructions).find('SHOVEL')

    @timer(part=2)
    def part_2(self):
        return Location(self.instructions).solve('X')


if __name__ == '__main__':
    with Timer('Total'):
        Dec07().run_day()
