from array import array
scores = array('d')
scores.append(98)
scores.append(99)
print(scores)
print(scores[1])

import array
my_array = array.array('i', [1,2,3])        # only integers are allowed
print(my_array)