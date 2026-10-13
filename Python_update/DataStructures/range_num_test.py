from bisect_module import get_numbers_range
from unittest import TestCase, main

class TestGetNumbersRange(TestCase):
    def setUp(self):
        self.numbers = [4, 5, 10, 10, 10, 10, 20, 25, 25, 25, 25, 25, 30, 32, 58]

    def test_range(self):
        self.assertEqual(
            get_numbers_range(self.numbers, 5, 40),
            [5, 10, 20, 25, 30, 32],
        )

if __name__ == "__main__":
    main()