import time
def fast_part():
    return sum(range(1000))
def slow_part():
    time.sleep(1)
    return "Done"

def main():
    fast_part()
    slow_part

if __name__ == "__main__":
    main()