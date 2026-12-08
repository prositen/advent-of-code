from python.src.common import Day, timer, Timer

class PassPassword:
    def __init__(self, seed, start, length):
        self.seed = seed
        self.start = start
        self.length = length

    def run(self):
        step = 1
        l = len(self.seed)
        needed_length = self.start + self.length
        while l < needed_length:
            start = step -1
            self.seed += self.seed[start:start+step][::-1]
            l += step
            step += 1
        return self.seed[self.start-1:self.start+self.length-1]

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
        return PassPassword(*self.instructions).run()

    @timer(part=2)
    def part_2(self):
        pass


if __name__ == '__main__':
    with Timer('Total'):
        Dec08().run_day()
