import socket
import threading
import select

# Server settings
HOST = '127.0.0.1'
PORT = 12345


# Function to handle communication between client A and client B
def handle_clients(client_A_socket, client_B_socket):
    while True:
        # Use select to handle multiple sockets without blocking
        read_sockets, _, _ = select.select([client_A_socket, client_B_socket], [], [])

        for sock in read_sockets:
            message = sock.recv(1024).decode('utf-8')
            if message == "EXIT":
                print("One of the clients sent 'EXIT'. Closing connections.")
                client_A_socket.send("DONE".encode('utf-8'))
                client_B_socket.send("DONE".encode('utf-8'))
                client_A_socket.close()
                client_B_socket.close()
                return

            # Forward the message to the other client
            if sock == client_A_socket:
                client_B_socket.send(message.encode('utf-8'))
            elif sock == client_B_socket:
                client_A_socket.send(message.encode('utf-8'))


# Function to start the server and accept client connections
def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen(2)
    print(f"Server listening on {HOST}:{PORT}")

    # Accept connections from clients
    client_A_socket, client_A_address = server_socket.accept()
    print(f"Client A connected from {client_A_address}")
    client_B_socket, client_B_address = server_socket.accept()
    print(f"Client B connected from {client_B_address}")

    # Handle clients communication
    handle_clients(client_A_socket, client_B_socket)


# Start the server
if __name__ == "__main__":
    start_server()
