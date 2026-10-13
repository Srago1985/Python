from is_sum_two import is_sum_two, is_sum_two_2, is_sum_two_3
from timer_decor import timer_decorator


numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
sum = 10

@timer_decorator
def performance_test_1(numbers, sum):
    return is_sum_two(numbers, sum)

@timer_decorator
def performance_test_2(numbers, sum):
    return is_sum_two_2(numbers, sum)

@timer_decorator
def performance_test_3(numbers, sum):
    return is_sum_two_3(numbers, sum)

if __name__ == "__main__":
    large_numbers = list(range(1, 10001))
    sum = 200000
    print("Performance test with large_numbers:")
    print(performance_test_1(large_numbers, sum))
    print(performance_test_2(large_numbers, sum))
    print(performance_test_3(large_numbers, sum))

