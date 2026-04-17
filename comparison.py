# comparison.py

import time

def compare(func, *args):
    start = time.time()
    result = func(*args)
    end = time.time()

    return result, end - start