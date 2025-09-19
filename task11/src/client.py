import socket
import threading



SERVER_ADDRESS = '127.0.0.1'
ROUTER_PORT = 12341  # The router's listening port
IS_INTERNAL = True  # Set to False if the client is external


def receive_messages(client_socket):
    """Continuously receives messages from the router."""
    while True:
        try:
            message = client_socket.recv(1024).decode()
            if not message:
                break
            print("\nReceived:", message)  # Display received message
        except Exception as e:
            print(f"Error receiving message: {e}")
            break
    client_socket.close()


def connect_to_router(desired_port: int):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((SERVER_ADDRESS, ROUTER_PORT))

        # Send connection type (0 for internal, 1 for external)
        connection_type = b'\x00' if IS_INTERNAL else b'\x01'
        port_bytes = desired_port.to_bytes(2, byteorder='big')

        client.sendall(connection_type + port_bytes)

        # Receive router's response
        response = client.recv(1)
        if not response or response[0] != 0:
            print("Connection rejected by router.")
            client.close()
            return

        print("Connected to router. Start chatting...")

        # Start listening for messages in a separate thread
        receive_thread = threading.Thread(target=receive_messages, args=(client,))
        receive_thread.daemon = True
        receive_thread.start()

        # Sending loop
        while True:
            msg = input("Enter message: ")
            if not msg:
                break
            client.sendall(msg.encode())

        client.close()

    except Exception as e:
        print(f"Error: {e}")

    finally:
        client.close()


if __name__ == '__main__':
    port = int(input("Enter port: "))  # Let the user choose the port
    connect_to_router(port)