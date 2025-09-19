import socket
import threading

# Server settings
HOST = '127.0.0.1'
PORT = 12345

# Function to handle receiving messages from the server
def receive_messages(client_socket):
    while True:
        try:
            message = client_socket.recv(1024).decode('utf-8')
            if message == "DONE":
                print("Server closed the connection.")
                client_socket.close()
                break
            print(f"Received from server: {message}")
        except:
            print("Error receiving message.")
            break

# Function to send messages to the server
def send_messages(client_socket):
    while True:
        message = input("Enter message (or 'EXIT' to quit): ")
        client_socket.send(message.encode('utf-8'))
        if message == "EXIT":
            break

# Function to start the client
def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((HOST, PORT))

    # Start thread for receiving messages
    threading.Thread(target=receive_messages, args=(client_socket,), daemon=True).start()

    # Start sending messages
    send_messages(client_socket)

# Start the client
if __name__ == "__main__":
    start_client()
