"""Example of authentication and encryption."""
import asyncio
import os
import sys
from python_bedrock.auth.security import SecurityManager
from python_bedrock.auth.xbox import XboxLiveAuth
from python_bedrock.auth.login import LoginHandler, create_login_packet
from python_bedrock.raknet.server import create_server
from python_bedrock.raknet.client import create_client

async def run_server():
    """Run an authenticated server example."""
    # Create server
    server, transport = await create_server(
        server_guid=12345,
        host="127.0.0.1",
        port=19132
    )
    
    # Set up security for each client
    security_managers: dict[tuple[str, int], SecurityManager] = {}
    
    # Set up connection handlers
    def on_connect(addr):
        print(f"Client connecting from {addr}")
        # Create security manager for new client
        security_managers[addr] = SecurityManager()
        
    def on_disconnect(addr):
        print(f"Client disconnected from {addr}")
        # Clean up security manager
        if addr in security_managers:
            del security_managers[addr]
        
    async def on_message(addr, data):
        try:
            # Get security manager for client
            security = security_managers.get(addr)
            if not security:
                return
                
            # Get packet ID
            packet_id = data[0]
            payload = data[1:]
            
            # Handle login sequence
            if packet_id == 0x01:  # Login
                print(f"Received login request from {addr}")
                login_handler = LoginHandler(
                    connection=None,  # Would be actual connection
                    security=security,
                    enforce_auth=True
                )
                await login_handler.handle_login_request(payload)
                
            elif packet_id == 0x02:  # Client handshake
                print(f"Received encryption handshake from {addr}")
                login_handler = LoginHandler(
                    connection=None,  # Would be actual connection
                    security=security
                )
                await login_handler.handle_client_handshake(payload)
                
            elif packet_id == 0x04:  # Client response
                print(f"Received login completion from {addr}")
                login_handler = LoginHandler(
                    connection=None,  # Would be actual connection
                    security=security
                )
                await login_handler.handle_client_response(payload)
                
            else:
                # Handle encrypted game packets
                if security.decrypt_cipher:
                    decrypted = security.decrypt_packet(payload)
                    print(f"Received encrypted packet from {addr}: {decrypted}")
                    
                    # Echo back encrypted
                    encrypted = security.encrypt_packet(decrypted)
                    server.send_message(addr, bytes([packet_id]) + encrypted)
                else:
                    print(f"Received unencrypted packet from {addr}: {payload}")
                    server.send_message(addr, data)
                    
        except Exception as e:
            print(f"Error handling message from {addr}: {e}")
    
    server.on_connect = on_connect
    server.on_disconnect = on_disconnect
    server.on_message = on_message
    
    print("Secure server running on 127.0.0.1:19132")
    
    try:
        while True:
            await asyncio.sleep(0.05)
            server.flush_queues()
    except asyncio.CancelledError:
        pass
    finally:
        server.close()
        transport.close()

async def run_client():
    """Run an authenticated client example."""
    # Create client
    client, transport = await create_client()
    
    # Set up Xbox Live auth
    xbox = XboxLiveAuth()
    
    # Set up security
    security = SecurityManager()
    
    # Track connection state
    encrypted = False
    
    # Set up connection handlers
    async def on_connect():
        print("Connected to server!")
        
        try:
            # Initialize encryption
            security.init_encryption()
            
            # Get Xbox Live tokens
            # NOTE: This requires valid Microsoft account
            """
            tokens = await xbox.authenticate(
                email="your-email@example.com",
                password="your-password"
            )
            """
            # For demo, generate fake chain
            chain_data = ["fake.chain.token"]
            client_data = "fake.client.token"
            
            # Create and send login packet
            login_data = create_login_packet(
                protocol_version=1,
                chain_data=chain_data,
                client_data=client_data
            )
            client.send_message(bytes([0x01]) + login_data)
            
        except Exception as e:
            print(f"Login failed: {e}")
            client.disconnect()
        
    def on_disconnect():
        print("Disconnected from server")
        
    async def on_message(data):
        nonlocal encrypted
        
        try:
            # Get packet ID
            packet_id = data[0]
            payload = data[1:]
            
            if packet_id == 0x03:  # Server handshake
                print("Received server encryption handshake")
                # Process server's public key
                security.compute_shared_secret(payload)
                
                # Enable encryption
                security.enable_encryption(security.secret_key)
                encrypted = True
                
                # Send encrypted response
                response = security.encrypt_packet(
                    security.chain_data.client_random
                )
                client.send_message(bytes([0x04]) + response)
                
            elif packet_id == 0x05:  # Server response
                print("Login complete!")
                
                # Send test message
                msg = b"Hello secure server!"
                if encrypted:
                    msg = security.encrypt_packet(msg)
                client.send_message(bytes([0xFF]) + msg)
                
            else:
                # Handle encrypted game packets
                if encrypted:
                    decrypted = security.decrypt_packet(payload)
                    print(f"Received encrypted packet: {decrypted}")
                else:
                    print(f"Received packet: {payload}")
                    
        except Exception as e:
            print(f"Error handling message: {e}")
    
    client.on_connect = on_connect
    client.on_disconnect = on_disconnect
    client.on_message = on_message
    
    # Connect to server
    print("Connecting to server...")
    await client.connect(("127.0.0.1", 19132))
    
    try:
        while True:
            await asyncio.sleep(0.05)
            client.flush_queues()
            
            # Send periodic encrypted message
            if encrypted:
                await asyncio.sleep(1)
                msg = f"Ping at {time.time()}".encode()
                encrypted_msg = security.encrypt_packet(msg)
                client.send_message(bytes([0xFF]) + encrypted_msg)
    except asyncio.CancelledError:
        pass
    finally:
        client.close()
        transport.close()

def main():
    """Run server or client based on command line argument."""
    if len(sys.argv) != 2 or sys.argv[1] not in ("server", "client"):
        print("Usage: python auth_example.py [server|client]")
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