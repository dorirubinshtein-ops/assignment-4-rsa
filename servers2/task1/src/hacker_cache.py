import random
import socket
import json
import threading
import logging
logging.basicConfig(
    filename='proxylog.log',
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
CACHE_SERVER_HOST = "localhost"
CACHE_SERVER_PORT = 12346
MAX_ITEMS_IN_CACHE = 10
CACHE = {
    "www.google.com": "142.215.1.0",
    "www.a.com": "142.215.1.0",
    "www.b.com": "142.215.1.0",
    "www.c.com": "142.215.1.0",
    "www.d.com": "142.215.1.0",
    "www.e.com": "142.215.1.0",
    "www.f.com": "142.215.1.0",
    "www.h.com": "142.215.1.0",
    "www.g.com": "142.215.1.0",
    "www.k.com": "142.215.1.0",
}
serverports = [12345]
DNS_PORT = serverports[random.randint(0, len(serverports))]


# Cache functions
def update_cache(url, ip):
    if len(CACHE.keys()) < MAX_ITEMS_IN_CACHE:
        CACHE[url] = ip
    else:
        first_key = list(CACHE.keys())[0]
        del CACHE[first_key]
        CACHE[url] = ip


def search_url_in_cache(url):
    # return the IP of the URL if it exists in the cache
    if url in CACHE.keys():
        return CACHE[url]
    return None


# Translate using the DNS server
def translate_url_using_dns(url: str):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((CACHE_SERVER_HOST, DNS_PORT))
        s.sendall(url.encode("UTF-8"))
        print(f"sent from cache to server: {url}")
        response = s.recv(1024).decode("UTF-8")
        print(f"received from server: {url}")
        update_cache(url, response)
        print(f"updated cache: {CACHE}")
        return response


# Handle requests from the DNS client
def handle_translation_request(connection: socket.socket):
    url = connection.recv(1024).decode("UTF-8")
    logging.debug(f"URL: {url}")
    print(f"cache received from client: {url}")
    with open("./blacklisted.txt", "r") as bl:
        for line in bl.readlines():
            dictionary: dict[str, str] = json.loads(line)

            if url in dictionary.keys():
                connection.send("rot in hell you filthy bastard".encode(""))
                return
    cache_ip = search_url_in_cache(url)
    if url in CACHE.keys():
        connection.send(cache_ip.encode("UTF-8"))
        print(f"cache sent to client: {cache_ip}")
        return
    else:
        server_res = translate_url_using_dns(url)
        connection.send(server_res.encode("UTF-8"))
        print(f"cache sent to client: {server_res}")
        return


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((CACHE_SERVER_HOST, CACHE_SERVER_PORT))

        s.listen()
        print("listening")
        while True:
            connection, address = s.accept()

            client_thread = threading.Thread(
                target=handle_translation_request, args=(connection,)
            )

            client_thread.start()


if __name__ == "__main__":
    main()
