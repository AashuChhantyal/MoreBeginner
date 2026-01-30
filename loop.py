# for loop – Iterates over a sequence (like a list, tuple, string, dictionary, or range).
# Loop through a collection
for name in ['Christopher', 'Susan', 'Aashu']:
    print(name)

# Looping a number of times
for index in range(0,2):
    print(index)

for i in range(5):
    print(i)


# while loop – Repeats a block of code as long as a condition is True.
# Loop through a condition
names = ['Chris', 'Susan', 'Aashu']
num = 0
while num < len(names):
    print(names[num])
    num = num + 1

count = 0
while count < 5:
    print(count)
    count += 1