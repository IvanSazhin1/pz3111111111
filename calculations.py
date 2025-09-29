import math
from decorators import log_call, measure_time, validate_range

@log_call
@measure_time
def square(x):
    return x ** 2

@log_call
def cube(x):
    return x ** 3

@measure_time
def sine(x):
    return math.sin(x)

@measure_time
def cosine(x):
    return math.cos(x)

@validate_range(-10, 10)
def exp_func(x):
    return math.exp(x)