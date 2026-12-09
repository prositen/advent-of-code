import math

from python.src.common import Day, timer, Timer


class PassPassword:
    def __init__(self, seed, start, length):
        self.seed = seed
        self.start = start
        self.length = length

    def brute(self):
        step = 1
        l = len(self.seed)
        needed_length = self.start + self.length
        while l < needed_length:
            start = step - 1
            self.seed += self.seed[start:start + step][::-1]
            l += step
            step += 1
        return self.seed[self.start - 1:self.start + self.length - 1]

    def calculate(self):
        actual_start = self.start + 100000000000000
        seed_len = len(self.seed)

        def _inverse_triangular(n):
            # I don't have the energy nor interest to actually understand this math.
            if n < seed_len:
                return self.seed[n]

            # String index disregarding seed
            tri_index = n - seed_len

            # The number of steps needed to generate a string of at least length n
            steps = (math.isqrt(8 * tri_index + 1) - 1) // 2

            # The actual string length after 'step' steps
            step_length = steps * (steps + 1) // 2

            # The position we'd copy from within the last step
            step_index = 2 * steps - (tri_index - step_length)

            return _inverse_triangular(step_index)

        return ''.join(_inverse_triangular(pos) for pos in range(actual_start - 1,
                                                                 actual_start + self.length - 1))


class Dec08(Day, year=2026, day=8, title='Word Pass'):

    @staticmethod
    def parse_instructions(instructions):
        return (
            instructions[0][6:],
            int(instructions[1][16:]),
            int(instructions[2][17:]),
        )

    @timer(part=1)
    def part_1(self):
        return PassPassword(*self.instructions).brute()

    @timer(part=2)
    def part_2(self):
        seed, start, length = self.instructions
        start += 100000000000000
        return PassPassword(*self.instructions).calculate()


if __name__ == '__main__':
    with Timer('Total'):
        Dec08().run_day()
