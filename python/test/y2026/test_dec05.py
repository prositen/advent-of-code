import unittest

from python.src.y2026.dec05 import Dec05, Append, Multiply, Divide, Oct, Bksp
from src.y2026.dec05 import Replace


class TestDec05(unittest.TestCase):

    def test_append(self):
        self.assertEqual('3', Append('3').calculate('0'))
        self.assertEqual('33', Append('3').calculate('3'))
        self.assertEqual('49', Append('9').calculate('4'))

    def test_multiply(self):
        self.assertEqual('0', Multiply('11').calculate('0'))
        self.assertEqual('1353', Multiply('123').calculate('11'))

    def test_divide(self):
        self.assertEqual('16', Divide('7').calculate('118'))
        self.assertEqual('2', Divide('7').calculate('16'))

    def test_replace(self):
        self.assertEqual('808', Replace('1', '8').calculate('101'))
        self.assertEqual('8', Replace('0', '8').calculate('0'))

    def test_oct(self):
        self.assertEqual('173', Oct().calculate('123'))
        self.assertEqual('255', Oct().calculate('173'))

    def test_bksp(self):
        self.assertEqual('2', Bksp().calculate('26'))
        self.assertEqual('0', Bksp().calculate('2'))

    data = [
        "[9] [*9] [/2] [1->9] [oct] [bksp]"
    ]

    def test_part_1(self):
        self.assertEqual(4268, Dec05(instructions=self.data).part_1())

    def test_part_2(self):
        self.assertEqual(35332647, Dec05(instructions=self.data).part_2())


if __name__ == '__main__':
    unittest.main()
