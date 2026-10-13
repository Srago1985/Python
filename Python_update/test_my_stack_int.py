import unittest
from my_stack_int import MyStackInt

class TestMyStackInt(unittest.TestCase):

    def test_push_pop(self):
        stack = MyStackInt()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        self.assertEqual(stack.pop(), 3)
        self.assertEqual(stack.pop(), 2)
        self.assertEqual(stack.pop(), 1)
        with self.assertRaises(IndexError):
            stack.pop()

    def test_max(self):
        stack = MyStackInt()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        self.assertEqual(stack.max(), 3)
        stack.pop()
        self.assertEqual(stack.max(), 2)
        stack.pop()
        self.assertEqual(stack.max(), 1)
        stack.pop()
        with self.assertRaises(IndexError):
            stack.max()

    def test_max_with_duplicates(self):
        stack = MyStackInt()
        stack.push(5)
        stack.push(5)
        stack.push(5)
        self.assertEqual(stack.max(), 5)
        stack.pop()
        self.assertEqual(stack.max(), 5)
        stack.pop()
        self.assertEqual(stack.max(), 5)
        stack.pop()
        with self.assertRaises(IndexError):
            stack.max()

    def test_max_after_pop(self):
        stack = MyStackInt()
        stack.push(10)
        stack.push(5)
        stack.push(20)
        stack.push(15)
        self.assertEqual(stack.max(), 20)  # max is 20
        stack.pop()  # remove 15
        self.assertEqual(stack.max(), 20)  # max still 20
        stack.pop()  # remove 20
        self.assertEqual(stack.max(), 10)  # max now 10

    def test_empty_stack_exceptions(self):
        stack = MyStackInt()
        with self.assertRaises(IndexError):
            stack.pop()
        with self.assertRaises(IndexError):
            stack.max()

if __name__ == '__main__':
    unittest.main()