# Working with path
# Grab the library
from pathlib import Path

# Where am I?
cwd = Path.cwd()
print('\nCurrent Working Directory:\n' + str(cwd))

# Combine parts to create  full path and file name
new_file = Path.joinpath(cwd, 'new_file.txt')
print('\nFull Path:' + str(new_file))

# Check if file exists
print('\nDoes that file exist? ' + str(new_file.exists()) + '\n')