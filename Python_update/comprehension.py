list_comprehension = [x**2 for x in range(10)]
print(list_comprehension)
import random
random_even_list = [random.randint(5, 49) * 2 for _ in range(10)]
print(random_even_list)

random_unique_list = [random.sample(range(10, 100), 1)[0] for _ in range(10)]
print(random_unique_list)