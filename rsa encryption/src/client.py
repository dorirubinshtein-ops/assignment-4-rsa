import socket
import threading
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

HOST = '127.0.0.1'
PORT = 5001

def load_public_key():
    with open("public.pem", "rb") as f:
        key = RSA.import_key(f.read())
    return key

def receive_messages(sock):
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                print("Disconnected from server")
                break
            print("\nReceived:", data.decode())
            print("Enter message: ", end="", flush=True)
        except Exception as e:
            print("Error receiving message:", e)
            break

def start_client():
    public_key = load_public_key()
    cipher_rsa = PKCS1_OAEP.new(public_key)

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((HOST, PORT))
    print(f"Connected to server at {HOST}:{PORT}")

    # הפעלה של thread לקבלת הודעות מהשרת
    recv_thread = threading.Thread(target=receive_messages, args=(client_socket,))
    recv_thread.daemon = True
    recv_thread.start()

    try:
        while True:
            message = input("Enter message: ")
            if not message:
                print("Exiting...")
                break
            encrypted_message = cipher_rsa.encrypt(message.encode())
            client_socket.sendall(encrypted_message)
    except KeyboardInterrupt:
        print("\nClient exiting...")
    finally:
        client_socket.close()

if __name__ == "__main__":
    start_client()
