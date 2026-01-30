# writer.py
from multiprocessing import shared_memory
import time

# 1. Create a shared memory block named 'MyMessage' (100 bytes)
shm = shared_memory.SharedMemory(name="MyMessage", create=True, size=100)

# 2. Write data to the buffer (encoded as bytes)
message = b"Hello from Program A!"
shm.buf[:len(message)] = message

print("Shared memory created. Message written.")
print("Run reader.py now. Waiting for 20 seconds...")

# Keep the memory alive so the reader can see it
time.sleep(20)

# 3. Clean up when finished
shm.close()
shm.unlink() # This destroys the shared memory