my_toy = ["Super Robot"]
friend_hold_toy = my_toy

# This print the "Mailbox Address"
print(f"My toy is at address: {id(my_toy)}")
print(f"Friend's toy is at address: {id(friend_hold_toy)}")

# If the numbers are the same. it's the same toy!
print(my_toy is friend_hold_toy)