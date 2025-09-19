import random
import socket


def client_program():
    host = socket.gethostname()  # as both code is running on same pc
    port = 5000  # socket server port number

    client_socket = socket.socket()  # instantiate
    client_socket.connect((host, port))  # connect to the server

    N = int(input(" -> "))  # take input
    number = int(random.random() * 1000)
    print("starting num",number)
    i = 0
    while i < N:
        client_socket.send(str(number + 1).encode())  # send message
        i += 1
        if i >= N:
            print("done")
            client_socket.send("done".encode())
            client_socket.close()
            return
        number = int(client_socket.recv(1024).decode())  # receive response
        print('Received from server: ' , number)  # show in terminal
        i += 1
    print("done")
    client_socket.send("done".encode())
    client_socket.close()  # close the connection


if __name__ == '__main__':
    client_program()
