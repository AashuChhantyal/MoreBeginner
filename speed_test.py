import timeit

power_time = timeit.timeit('[i**2 for i in range(1000)]', number=10000)
multi_time = timeit.timeit('[i*i for i in range(1000)]', number=10000)

print(f"Power time: {power_time:.4f} seconds")
print(f"Multiplication time: {multi_time:.4f} seconds")

diff = (power_time-multi_time)/power_time *100
print(f"Multiplication time is {diff:.2f} times faster than Power")