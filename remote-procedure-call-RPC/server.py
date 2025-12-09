# server.py
from xmlrpc.server import SimpleXMLRPCServer

def add_numbers(x, y):
    return x + y

def sub_numbers(x, y):
    return x - y

def multiply_numbers(x, y):
    return x * y

if __name__ == "__main__":
    # Bind server to localhost on port 8000
    server = SimpleXMLRPCServer(("localhost", 8000), allow_none=True)
    # Register functions so clients can call them by name
    server.register_function(add_numbers, "add")
    server.register_function(sub_numbers, "sub")
    server.register_function(multiply_numbers, "multiply")

    print("RPC server is running on http://localhost:8000")
    try:
        # Start server loop (blocking)
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped by user.")
