x = 42
y = 0
print()
try:
    print(x / y)
except ZeroDivisionError as e:
    print('Not divisible by zero')
else:
    print('Something;s went wrong')
finally:
    print('This is our clean up code')
print()