import time
from numba import jit

def standard_sum(n):
    total = 0
    for i in range(n):
        total += i*i
    return total

@jit(nopython=True)
def numba_sum(n):
    total = 0
    for i in range(n):
        total += i*i
    return total

N = 10_000_000_000

start = time.time()
standard_sum(N)
st_time = time.time()-start
print(f"Standard time: {st_time:.4f} seconds")

start = time.time()
numba_sum(N)
numba_first = time.time() - start
print(f"Numba (first) time: {numba_first:.4f} seconds")

start = time.time()
numba_sum(N)
numba_time = time.time() - start
print(f"Numba (second): {numba_time:.4f} seconds")

improvement = st_time/numba_time
print(f"Numba is {improvement:.2f} x times the standard.")