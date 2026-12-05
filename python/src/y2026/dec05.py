import sys
from collections import deque

from python.src.common import Day, timer, Timer


class Button:
    def __init__(self, value: str):
        self.value = value

    def calculate(self, value: str):
        return self.value

    @staticmethod
    def from_label(label):
        match label[0]:
            case '*':
                return Multiply(label[1:])
            case '/':
                return Divide(label[1:])
            case 'o':
                return Oct()
            case 'b':
                return Bksp()
            case _:
                if '->' in label:
                    _from, _to = label.split('->')
                    return Replace(_from, _to)
                return Append(label)


class Append(Button):
    def calculate(self, value):
        if value == '0':
            return self.value
        return value + self.value

    def __repr__(self):
        return f'<Append {self.value}>'


class Multiply(Button):
    def calculate(self, value):
        return str(int(value) * int(self.value))

    def __repr__(self):
        return f'<Multiply {self.value}>'


class Divide(Button):
    def calculate(self, value):
        return str(int(value) // int(self.value))

    def __repr__(self):
        return f'<Divide {self.value}>'


class Replace(Button):
    def __init__(self, value: str, new_value: str):
        super().__init__(value)
        self.new_value = new_value

    def calculate(self, value):
        return value.replace(self.value, self.new_value)

    def __repr__(self):
        return f'<Replace {self.value} -> {self.new_value}>'


class Oct(Button):
    def __init__(self, value: str = ''):
        super().__init__(value)

    def calculate(self, value):
        return oct(int(value))[2:]

    def __repr__(self):
        return f'<Oct>'


class Bksp(Button):
    def __init__(self, value: str = ''):
        super().__init__(value)

    def calculate(self, value):
        if len(value) == 1:
            return '0'
        return value[:-1]

    def __repr__(self):
        return f'<Bksp>'


class FancyMicrowave:
    def __init__(self, buttons, screen_size=None):
        self.screen_size = screen_size
        self.buttons = [Button.from_label(button) for button in buttons]

    def reachable_numbers(self, button_presses: int | None = None) -> list:
        to_visit = deque()
        has_seen = set()
        to_visit.append(('0', 0))
        while to_visit:
            number, presses = to_visit.popleft()
            if number in has_seen:
                continue

            has_seen.add(number)

            if button_presses and presses == button_presses:
                continue

            for button in self.buttons:
                next_number = button.calculate(number)
                if self.screen_size and len(next_number) > self.screen_size:
                    continue
                to_visit.append((next_number, presses + 1))

        return [int(x) for x in has_seen]


class Dec05(Day, year=2026, day=5, title='Rhythmic Factory'):

    @staticmethod
    def parse_instructions(instructions):
        return [
            word[1:-1] for word in instructions[0].split(' ')
        ]

    @timer(part=1)
    def part_1(self):
        micro = FancyMicrowave(self.instructions)
        return sum(micro.reachable_numbers(button_presses=3))

    @timer(part=2)
    def part_2(self):
        micro = FancyMicrowave(self.instructions, screen_size=4)
        return sum(micro.reachable_numbers())


if __name__ == '__main__':
    with Timer('Total'):
        Dec05().run_day()
