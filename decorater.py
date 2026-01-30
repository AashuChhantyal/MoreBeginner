def logger(func):
    def wrapper():
        print("Logging the execution")
        func()
        print("Done logging")
    return wrapper

@ logger
def sample():
    print("--Inside sample Function")

sample()