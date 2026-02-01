# Working with files
from pathlib import Path
cwd = Path.cwd()
demo_file = Path(Path.joinpath(cwd, 'demo.txt'))

# Get the file name
print('\nFile Name: ' + demo_file.name)

# Get the extension
print('\nFile suffix: ' + demo_file.suffix)

# Get the folder
print('\nFile folder: ' + demo_file.parent.name)

# Get the size
print('\nFile size: ' + str(demo_file.stat().st_size) + '\n')