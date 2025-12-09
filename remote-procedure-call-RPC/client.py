# client.py
from xmlrpc.client import ServerProxy

if __name__ == "__main__":
    # Create a proxy object that represents the remote server
    proxy = ServerProxy("http://localhost:8000/", allow_none=True)

    # Call remote functions as if they were local
    addResult = proxy.add(2, 3)
    subResult = proxy.sub(10, 4)
    mulResult = proxy.multiply(6, 7)

    print("add(2,3) =", addResult)
    print("sub(10,4) =", subResult)
    print("multiply(6,7) =", mulResult)
