#Create a test file
with open("mmap_test.txt",'wb') as f:
    f.write(b"Python is fast, but mmap makes the large files faster")

import mmap
with open("mmap_test.txt",'rb') as f:
    with mmap.mmap(f.fileno(), length=0, access=mmap.ACCESS_READ) as mm:
        position=mm.find(b"mmap")
    
        if position != -1:
            print(f"Word(mmap) found at: {position}")
            print(f"Data around word: {mm[position:position+10]}")
        else:
            print("Word not found.")