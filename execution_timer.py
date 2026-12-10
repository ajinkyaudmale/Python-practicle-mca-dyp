# Write a decorator timer that prints the execution time of any function it decorates. It must work with functions that take arguments and must return the original function's result.
import time
import functools

# Define timer decorator
def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()
        print("Execution time:", end - start, "seconds")

        return result

    return wrapper


# Apply decorator
@timer
def add(a, b):
    return a + b


# Function call
result = add(10, 20)

print("Result:", result)