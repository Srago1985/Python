from functools import wraps
from time import time, perf_counter

def timer_decorator(func):    
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = perf_counter() 
        result = func(*args, **kwargs)
        end_time = perf_counter()
        print(f"Function {func.__name__} took {end_time - start_time} seconds")
        return result
    return wrapper