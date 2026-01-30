import dis

def process_data():
    return [i**2 for i in range(10)]
print("---CPython Byte Instructions---")
dis.dis(process_data)