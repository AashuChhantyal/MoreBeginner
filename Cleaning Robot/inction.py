import sys

# 1. We create a "Toy"
my_toy = ["Super Robot"]

# 2. How many people are 'pointing' to it?
# Note:getrefcount always shows +1 because the function itself is looking at it
print(f"People playing with the toy: {sys.getrefcount(my_toy) - 1}")

# 3. Give the same toy to a friend (another name for the same object)
friend_hold_toy = my_toy
print(f"Now {sys.getrefcount(my_toy) - 1} people are holding it!")

# 4. You nd your friend stop playing (delete the reference)
del my_toy
del friend_hold_toy

# The counter hit zero!
# Python's "Cleaning Robot" just saw the empty toy and threw it away.