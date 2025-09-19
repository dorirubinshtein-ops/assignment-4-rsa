import socket
import json
import threading

PORT = 12345


# Cache functions
def search_url_in_database(url: str):
    with open("./db.txt", "r") as db:
        for line in db.readlines():
            dictionary: dict[str, str] = json.loads(line)

            if url in dictionary.keys():
                return dictionary[url]


# Handle requests from the caching server
def handle_translation_requests(connection: socket.socket):
    url = connection.recv(1024).decode("UTF-8")
    print(f"server received from cache: {url}")
    found_ip = search_url_in_database(url)

    connection.sendall(found_ip.encode("UTF-8"))
    print(f"server sent to cache: {found_ip}")


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("localhost", PORT))
        s.listen()

        while True:
            connection, address = s.accept()

            client_thread = threading.Thread(
                target=handle_translation_requests, args=(connection,)
            )

            client_thread.start()


if __name__ == "__main__":
    main()
