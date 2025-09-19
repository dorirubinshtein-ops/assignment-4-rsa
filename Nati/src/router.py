import socket
import threading

LISTENING_PORT = 12341
SERVER_ADDRESS = '127.0.0.1'
Inner_network = {}
Outer = {}


def handle_conversation(sock1, sock2):
    def forward_messages(source, destination):
        while True:
                data = source.recv(1024)
                if not data:
                    break
                destination.sendall(data)
        source.close()
        destination.close()

    threading.Thread(target=forward_messages, args=(sock1, sock2), daemon=True).start()
    threading.Thread(target=forward_messages, args=(sock2, sock1), daemon=True).start()


def handle_new_connection(sock, is_internal, port):
    if is_internal:
        if port in Inner_network:
            sock.sendall(b'\x01')
            sock.close()
            return
        Inner_network[port] = sock
        sock.sendall(b'\x00')
        print(f"Internal connection established on port {port}")

        if port in Outer:
            for external_sock in Outer[port]:
                handle_conversation(sock, external_sock)

    else:
        if port not in Outer:
            Outer[port] = []
        Outer[port].append(sock)
        sock.sendall(b'\x00')
        print(f"External connection established on port {port}")

        if port in Inner_network:
            internal_sock = Inner_network[port]
            handle_conversation(internal_sock, sock)


def listen_for_connections():
    router = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    router.bind((SERVER_ADDRESS, LISTENING_PORT))
    router.listen(100)
    print("Router listening...")

    while True:
        conn, _ = router.accept()
        data = conn.recv(3)

        if len(data) != 3:
            conn.close()
            continue

        port = int.from_bytes(data[:2], 'big')
        is_internal = (data[2] == 1)

        threading.Thread(target=handle_new_connection, args=(conn, is_internal, port)).start()


if __name__ == '__main__':
    listen_for_connections()
