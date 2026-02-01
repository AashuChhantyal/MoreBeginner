# Long running operations, such as making REST calls, impact an application's performance. There are many strategies for allowing execution to continue while waiting for an operation to complete in the background. We'll explore how promises and async/await work in Python.

# Running our aiohttp demo
# Install aiohttp
import aiohttp
from timeit import default_timer
import requests

def load_data(delay):
    print(f'Starting {delay} second timer')
    text = requests.get(f'http://httpbin.org/delay/{delay}').text
    return text

def run_demo():
    start_time = default_timer()

    two_result = load_data(2)
    three_result = load_data(3)

    elapsed_time = default_timer() - start_time
    print(f'The operation took {elapsed_time:.2} seconds')

def main():
    run_demo()

main()