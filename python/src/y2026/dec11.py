from python.src.common import Day, timer, Timer


class WarehouseComputer:

    def __init__(self, instructions):
        self.instructions = instructions
        self.accumulator = 0

    def locate(self, item_number):
        self.accumulator = item_number

        for instruction in self.instructions:
            (op, value, cmp_op, cmp_value) = instruction

            if cmp_op == '<' and self.accumulator >= cmp_value:
                continue
            elif cmp_op == '>' and self.accumulator <= cmp_value:
                continue

            if op == '+':
                self.accumulator += value
            else:
                self.accumulator = value - self.accumulator

        return self.accumulator

    @staticmethod
    def merge(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
        merged = []
        for r_start, r_stop in sorted(ranges):
            if r_stop < r_start:
                continue
            if merged and r_start <= merged[-1][1] + 1:
                last = merged[-1]
                merged[-1] = (last[0], max(last[1], r_stop))
            else:
                merged.append((r_start, r_stop))
        return merged

    def backtrack(self, target_number: int):
        """
        Iterate instructions from the end, calculate them backwards
        and keep track of ranges instead of actual numbers.

        :param target_number:
        :return: The input leading to the target number
        """
        ranges = [(target_number, target_number)]
        for (op, value, cmp_op, cmp_value) in self.instructions[::-1]:
            next_ranges = []
            for range_start, range_end in ranges:

                if op == '+':
                    new_start, new_end = range_start - value, range_end - value
                else:
                    new_start, new_end = value - range_end, value - range_start

                if cmp_op is None:
                    next_ranges.append((new_start, new_end))


                elif cmp_op == '<':
                    next_ranges.append((new_start, min(new_end, cmp_value - 1)))
                    next_ranges.append((max(range_start, cmp_value), range_end))
                else:
                    next_ranges.append((max(new_start, cmp_value + 1), new_end))
                    next_ranges.append((range_start, min(range_end, cmp_value)))
            ranges = self.merge(next_ranges)
        return sum(stop - start + 1 for start, stop in ranges)


class Dec11(Day, year=2026, day=11, title='Sprawling Warehouse'):

    @staticmethod
    def parse_instructions(instructions):
        _instructions = list()
        for i in instructions:
            words = i.split(' ')
            if words[3] == '+':
                if len(words) == 9:
                    parsed = ('+', int(words[4]), words[7], int(words[8]))
                else:
                    parsed = ('+', int(words[4]), None, None)
            else:  # '-'
                if len(words) == 9:
                    parsed = ('-', int(words[2]), words[7], int(words[8]))
                else:
                    parsed = ('-', int(words[2]), None, None)
            _instructions.append(parsed)

        return _instructions

    @timer(part=1)
    def part_1(self):
        c = WarehouseComputer(self.instructions)
        return c.locate(2026)

    @timer(part=2)
    def part_2(self):
        c = WarehouseComputer(self.instructions)
        return c.backtrack(2026)


if __name__ == '__main__':
    with Timer('Total'):
        Dec11().run_day()
