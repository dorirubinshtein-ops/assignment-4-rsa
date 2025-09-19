import socket
import threading

LISTENING_PORT = 12341
SERVER_ADDRESS = '127.0.0.1'


def receive_messages(client_socket, stop_event):
    while not stop_event.is_set():
        response = client_socket.recv(1024).decode()
        if not response:
            break
        print(f"\nReceived from external: {response}")


def send_messages(client_socket, stop_event):
    while not stop_event.is_set():
        msg = input("Enter message to send to external client: ")
        client_socket.sendall(msg.encode())


def connect_to_router():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((SERVER_ADDRESS, LISTENING_PORT))
    client.sendall((1000).to_bytes(2, 'big') + bytes([1]))

    status = client.recv(1)
    if status == b'\x00':
        print("Connected successfully.")
    elif status == b'\x01':
        print("Port is already in use.")
        return

    stop_event = threading.Event()

    receiver_thread = threading.Thread(target=receive_messages, args=(client, stop_event))
    sender_thread = threading.Thread(target=send_messages, args=(client, stop_event))

    receiver_thread.start()
    sender_thread.start()

    sender_thread.join()
    receiver_thread.join()


if __name__ == '__main__':
    connect_to_router()
