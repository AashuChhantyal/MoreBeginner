from numba import jit
@jit(nopython= True)
def add(a,b):
    return a+b

result = add(10,20)
print(f"The result of Numba add: {result}")