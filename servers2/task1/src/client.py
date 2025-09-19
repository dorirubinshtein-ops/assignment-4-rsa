import socket

CACHE_SERVER_HOST = "localhost"
CACHE_SERVER_PORT = 12346


def translate_url(url):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((CACHE_SERVER_HOST, CACHE_SERVER_PORT))
        s.sendall(url.encode("UTF-8"))
        print(f"sent from client to cache: {url}")

        data = s.recv(1024).decode("UTF-8")
        print(f"sent from cache: {data}")

        return data


def run_dns_client():
    while True:
        url = input("Enter a URL address to translate: ")
        print("The IP of this URL is:", translate_url(url))


if __name__ == "__main__":
    run_dns_client()
