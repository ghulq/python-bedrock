"""Example RakNet server and client usage."""
import asyncio
import signal
import sys
from python_bedrock.raknet.server import create_server
from python_bedrock.raknet.client import create_client
from python_bedrock.raknet.protocol import Reliability, Priority

async def run_server():
    """Run a RakNet server example."""
    # Create server with random GUID
    server, transport = await create_server(
        server_guid=12345,
        host="127.0.0.1",
        port=19132
    )
    
    # Set up connection handlers
    def on_connect(addr):
        print(f"Client connected from {addr}")
        # Send welcome message
        server.send_message(addr, b"Welcome to the server!")
        
    def on_disconnect(addr):
        print(f"Client disconnected from {addr}")
        
    def on_message(addr, data):
        print(f"Message from {addr}: {data}")
        # Echo message back
        server.send_message(addr, f"Echo: {data}".encode())
    
    server.on_connect = on_connect
    server.on_disconnect = on_disconnect
    server.on_message = on_message
    
    # Set up signal handlers
    loop = asyncio.get_event_loop()
    
    def signal_handler():
        print("\nShutting down...")
        server.close()
        transport.close()
        loop.stop()
    
    loop.add_signal_handler(signal.SIGINT, signal_handler)
    loop.add_signal_handler(signal.SIGTERM, signal_handler)
    
    print("Server running on 127.0.0.1:19132")
    
    try:
        # Main server loop
        while True:
            await asyncio.sleep(0.05)  # 50ms tick rate
            server.flush_queues()
    except asyncio.CancelledError:
        pass
    finally:
        server.close()
        transport.close()

async def run_client():
    """Run a RakNet client example."""
    # Create client
    client, transport = await create_client()
    
    # Set up connection handlers
    def on_connect():
        print("Connected to server!")
        # Send test message
        client.send_message(b"Hello server!")
        
    def on_disconnect():
        print("Disconnected from server")
        
    def on_message(data):
        print(f"Message from server: {data}")
    
    client.on_connect = on_connect
    client.on_disconnect = on_disconnect
    client.on_message = on_message
    
    # Connect to server
    print("Connecting to server...")
    await client.connect(("127.0.0.1", 19132))
    
    try:
        # Main client loop
        while True:
            await asyncio.sleep(0.05)  # 50ms tick rate
            client.flush_queues()
            
            # Send periodic message
            if client.connected:
                client.send_message(b"Ping")
                await asyncio.sleep(1)
    except asyncio.CancelledError:
        pass
    finally:
        client.close()
        transport.close()

def main():
    """Run server or client based on command line argument."""
    if len(sys.argv) != 2 or sys.argv[1] not in ("server", "client"):
        print("Usage: python example.py [server|client]")
        sys.exit(1)
        
    loop = asyncio.get_event_loop()
    
    try:
        if sys.argv[1] == "server":
            loop.run_until_complete(run_server())
        else:
            loop.run_until_complete(run_client())
    except KeyboardInterrupt:
        pass
    finally:
        loop.close()

if __name__ == "__main__":
    main()