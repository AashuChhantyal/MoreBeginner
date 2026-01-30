with open("mmap_test.tx", 'wb') as f:
    print(f"Python is fast, but mmap makes larger files even faster.")

import mmap
with open("mmap_test.txt", 'r+b') as f:
    with mmap.mmap(f.fileno(), length=0, access=mmap.ACCESS_WRITE) as mm:
        pos= mm.find(b'fast')

        if pos!= -1:
            mm[pos:pos+4] = b"NIJU"
            mm.flush()
            print(f"Succeed!Replace 'fast' with byte {pos}")
        else:
            print("Word not found")

with open("mmap_test.txt", 'r') as f:
    print(f"Updated content: {f.read()}")