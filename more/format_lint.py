# x = 42

# def demo():
#     return "wibble"
#     print("Hello")

def print_hello(name: str) -> str:
    """
    Greets the user by name

    Parameters:
        name (str): The name of user
    Returns:
        str: The greeting
    """
    print('Hello, ' + name)

print_hello()