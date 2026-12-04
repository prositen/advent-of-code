from python.src.common import Day, timer, Timer


class BarcodeGuesser:

    def __init__(self, barcode: str):
        self.barcode = barcode

    def guess(self):
        for i_length in range(1, len(self.barcode) + 1):
            if all(
                    len(set(self.barcode[pos::i_length]) - {'?'}) <= 1
                    for pos in range(i_length)
            ):
                return i_length
        return len(self.barcode)


class Dec04(Day, year=2026, day=4, title='Perilous Pier'):

    @timer(part=1)
    def part_1(self):
        lengths = [BarcodeGuesser(barcode).guess()
                   for barcode in self.instructions]
        return sum(lengths)

    @timer(part=2)
    def part_2(self):
        giant_barcode = ''.join(self.instructions)
        return BarcodeGuesser(giant_barcode).guess()


if __name__ == '__main__':
    with Timer('Total'):
        Dec04().run_day()
