import socket
import threading
# Dictionary to keep track of active connections
nat_table = {}
SERVER_ADDRESS = '127.0.0.1'
LISTENING_PORT = 12341

def handle_new_connection(is_from_network: bool, port: int, sock: socket.socket):
    """Handles a new connection made to the router

    Args:
        is_from_network: True if the client is from the internal network, False otherwise
        port: The port specified by the client
        sock: The socket connected to the client
    """
    global nat_table

    if is_from_network:
        # Check if port is already in use
        if port in nat_table:
            sock.sendall(bytes([1]))  # Port is already taken
            return

        # Assign an external port dynamically (simple example using the same port)
        nat_table[port] = {'internal_socket': sock, 'external_socket': None}
        sock.sendall(bytes([0]))  # Connection successful
    else:
        # Check if the port exists in the NAT table
        if port not in nat_table or nat_table[port]['internal_socket'] is None:
            sock.sendall(bytes([2]))  # No one is listening on this port
            return

        # Store the external socket and notify success
        nat_table[port]['external_socket'] = sock
        sock.sendall(bytes([0]))  # Connection successful


import socket
import threading

def handle_conversation(inner_client_socket: socket.socket, outer_client_socket: socket.socket):
    """Handles a conversation between two clients - one from inside the router, one from outside"""

    def forward_data(source: socket.socket, destination: socket.socket):
        """Forwards data between two sockets."""
        try:
            while True:
                data = source.recv(1024)
                if not data:
                    break  # Exit if the connection is closed
                print(f"Forwarding data: {data.decode()}")  # Debugging statement
                destination.sendall(data)
        except Exception as e:
            print(f"Connection error: {e}")
        finally:
            source.close()
            destination.close()

    # Start two threads for bidirectional communication
    thread1 = threading.Thread(target=forward_data, args=(inner_client_socket, outer_client_socket))
    thread2 = threading.Thread(target=forward_data, args=(outer_client_socket, inner_client_socket))

    thread1.start()
    thread2.start()

    thread1.join()
    thread2.join()


def listen_for_connections():
    """Listens for connections made to the router"""
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((SERVER_ADDRESS, LISTENING_PORT))
    server_socket.listen(5)
    print(f"Router listening on port {LISTENING_PORT}...")

    while True:
        client_socket, addr = server_socket.accept()
        print(f"New connection from {addr}")

        # Receive the first byte to determine if it's an internal or external client
        initial_data = client_socket.recv(1)
        if not initial_data:
            client_socket.close()
            continue

        is_from_network = initial_data[0] == 0  # 0 for internal, 1 for external

        # Receive the requested port (next 2 bytes)
        port_data = client_socket.recv(2)
        if len(port_data) < 2:
            client_socket.close()
            continue

        port = int.from_bytes(port_data, byteorder='big')

        # Handle the connection in a new thread
        thread = threading.Thread(target=handle_new_connection, args=(is_from_network, port, client_socket))
        thread.start()


if __name__ == '__main__':
    listen_for_connections()
