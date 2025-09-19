import socket
import threading


def listen_for_notifications(client_socket):
    while True:
        response = client_socket.recv(1024).decode()
        if response:
            print(response)


def start_client(host='localhost', port=12345):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect((host, port))

        # Start a thread to listen for notifications
        listener_thread = threading.Thread(target=listen_for_notifications, args=(client_socket,))
        listener_thread.daemon = True
        listener_thread.start()

        while True:
            user_input = input("Enter your choice (1-4 for tasks, 0 to exit): ")
            client_socket.sendall(user_input.encode())
            if user_input == '0':
                break


if __name__ == "__main__":
    start_client()
