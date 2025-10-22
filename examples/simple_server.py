"""Simple example showing how to create a server instance.

This is a stub/example for documentation and local exploration only.
"""
from python_bedrock import createServer


def main():
    srv = createServer('0.0.0.0', 19132)
    print('Created server:', srv)


if __name__ == '__main__':
    main()
