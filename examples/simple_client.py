"""Simple example showing how to create a client instance and connect (non-blocking stub).

This example is intentionally minimal and does not perform a real network connection in tests.
"""
from python_bedrock import createClient


def main():
    # Create a client instance
    client = createClient('127.0.0.1', 19132)
    print('Created client:', client)


if __name__ == '__main__':
    main()
