import socket
import threading
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

HOST = '127.0.0.1'
PORT = 5001

clients = []  # רשימת הלקוחות (socket objects)
clients_lock = threading.Lock()  # נעילה לגישה בטוחה לרשימת הלקוחות


def load_private_key():
    with open("private.pem", "rb") as f:
        key = RSA.import_key(f.read())
    return key


def handle_client(client_socket, client_id, cipher_rsa):
    try:
        while True:
            data = client_socket.recv(256)
            if not data:
                print(f"Client {client_id} disconnected")
                break
            try:
                decrypted = cipher_rsa.decrypt(data)
                message = decrypted.decode()
                print(f"Received from client {client_id}: {message}")

                # שליחה ללקוח השני (אם קיים)
                with clients_lock:
                    for i, c in enumerate(clients):
                        if i != client_id:
                            c.sendall(decrypted)
            except Exception as e:
                print(f"Error decrypting message from client {client_id}: {e}")
    finally:
        with clients_lock:
            clients.remove(client_socket)
        client_socket.close()


def start_server():
    private_key = load_private_key()
    cipher_rsa = PKCS1_OAEP.new(private_key)

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen(2)
    print(f"Server listening on {HOST}:{PORT}")

    while True:
        client_socket, addr = server_socket.accept()
        with clients_lock:
            clients.append(client_socket)
            client_id = len(clients) - 1
        print(f"Client {client_id} connected from {addr}")

        thread = threading.Thread(target=handle_client, args=(client_socket, client_id, cipher_rsa))
        thread.daemon = True  # אם תרצה שהשרת ייסגר עם סגירת התהליך הראשי
        thread.start()


if __name__ == "__main__":
    start_server()
