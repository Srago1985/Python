from bisect import bisect_left, bisect_right


def get_numbers_range(numbers, start, end):
    left_index = bisect_left(numbers, start)
    right_index = bisect_right(numbers, end)
    return numbers[left_index:right_index]
