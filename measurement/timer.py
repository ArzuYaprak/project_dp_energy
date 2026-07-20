import time

def measure_time(func, *args):
    start = time.time()
    func(*args)
    end = time.time()
    return end - start
