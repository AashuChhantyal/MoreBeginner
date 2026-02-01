# How lambda work
# def sorter(item):
#     """
#     Purpose: 
#     """
#     return item['name']
#  end def
# lambda item: item['name']

# Let's sort by name length (short to long )
# Using Function
# def sorter(item):
#     return item['name']

presenters = [
    { 'name': 'Susan', 'age': 50 },
    {'name': 'Christopher', 'age': 47}
]

# presenters.sort(key= sorter)
# presenters.sort(key= lambda item: item['name'])
presenters.sort(key= lambda item: len(item['name']))

# print('-- Alphabetically --')
print('-- Length --')
print(presenters)