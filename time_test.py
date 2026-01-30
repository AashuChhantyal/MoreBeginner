from timeit import timeit

list_test = "999 in[i for i in range(1000)]"
set_test = "999 in {i for i in range(1000)}"

t1= timeit(list_test, number=10000)
t2= timeit(set_test, number=10000)

print(f"List Search: {t1:.4f} seconds")
print(f"Set Search: {t2:.4f} seconds")