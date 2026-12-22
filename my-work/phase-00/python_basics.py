import time
import numpy as np

nums = list(range(1_000_000))
arr = np.arange(1_000_000)

start = time.perf_counter()
doubled_list = [n * 2 for n in nums]
print("list :", time.perf_counter() - start)

start = time.perf_counter()
doubled_arr = arr * 2
print("numpy:", time.perf_counter() - start)