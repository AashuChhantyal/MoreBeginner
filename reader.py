# reader.py
from multiprocessing import shared_memory

# 1. Attach to the existing shared memory block
try:
    existing_shm = shared_memory.SharedMemory(name="MyMessage")
    
    # 2. Read the bytes from the buffer and decode them
    # We read 21 bytes because that's our message length
    raw_data = bytes(existing_shm.buf[:21])
    print(f"Program B read: {raw_data.decode()}")
    
    # 3. Close the connection
    existing_shm.close()
except FileNotFoundError:
    print("Memory block 'MyMessage' not found. Is writer.py running?")