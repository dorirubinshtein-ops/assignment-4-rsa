import json
import socket
import datetime
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QFileDialog, QLabel, QVBoxLayout
import os
from PyQt5.QtCore import Qt
import sys

LISTENING_PORT = 12345
SERVER_ADDRESS = "127.0.0.1"


def connect():
    global client_socket
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((socket.gethostname(), LISTENING_PORT))


entries = []


class f:
    def __init__(self, name: str, window):
        global client_socket
        global files
        payload = {"command": "list"}
        client_socket.send(json.dumps(payload).encode())
        print("get list")
        files = client_socket.recv(1024).decode()
        if not files:
            print("empty check")
        files = json.loads(files)
        self.window = window
        self.name = name
        self.h = len(entries) * 50 + 200
        self.b_delete = QPushButton("delete", self.window)
        self.txt = QLabel(name, self.window)
        filepath = files.get(name)  # Get full path from server file list
        if filepath and os.path.exists(filepath):
            size = os.path.getsize(filepath)
            mod_time = datetime.datetime.fromtimestamp(os.path.getmtime(filepath)).strftime("%Y-%m-%d %H:%M:%S")
        else:
            size = 0
            mod_time = "N/A"

        self.date = QLabel(mod_time, self.window)
        self.size = QLabel(f"{size} bytes", self.window)
        self.size.move(375, len(entries) * 50 + 200)
        self.date.move(375, len(entries) * 50 + 225)
        self.b_delete.move(125, len(entries) * 50 + 200)
        self.b_download = QPushButton("download", self.window)
        self.b_download.move(250, len(entries) * 50 + 200)
        self.txt.move(25, len(entries) * 50 + 200)
        self.b_delete.clicked.connect(self.delete)
        self.b_download.clicked.connect(self.download)
        font = self.date.font()
        font.setPointSize(font.pointSize() - 1)  # Reduce by 1 point

        self.date.setFont(font)
        self.size.setFont(font)

    def delete(self):
        global client_socket
        payload = {"command": "delete",
                   "filename": self.name}
        client_socket.send(json.dumps(payload).encode())
        print(client_socket.recv(1024).decode())
        print("get delete")
        files.pop(self.name, None)
        self.txt.hide()
        self.b_delete.hide()
        self.b_download.hide()
        self.size.hide()
        self.date.hide()
        if self in entries:
            entries.remove(self)

        # Shift widgets above
        for e in entries:
            if e.h > self.h:
                e.h -= 50
                e.txt.move(25, e.h)
                e.b_delete.move(125, e.h)
                e.b_download.move(250, e.h)
                e.date.move(375, e.h)
                e.size.move(375, e.h + 25)


    def download(self):
        payload = {"command": "download", "filename": self.name}
        client_socket.send(json.dumps(payload).encode())
        print(client_socket.recv(1024).decode())

    def show(self):
        self.txt.show()
        self.b_delete.show()
        self.b_download.show()
        self.date.show()
        self.size.show()


def upload():
    if file == "":
        print("nothing selected")
        return

    payload = {"command": "upload", "filename": file, "size": os.path.getsize(file)}
    client_socket.send(json.dumps(payload).encode())
    print("sent upload request")

    response = client_socket.recv(1024).decode()
    print("Server response:", response)

    if response == "exists!":
        print("File already exists. Not adding again.")
        return

    if response == "nothing":
        print("No file was sent.")
        return

    if response == "all_good":
        fname = os.path.basename(file)
        for entry in entries:
            if entry.name == fname:
                print("Already displayed.")
                return

        thing = f(fname, window)
        entries.append(thing)
        thing.show()


def choose():
    global file
    file, _ = QFileDialog.getOpenFileName(window, "Open File", "", "All Files (*)")
    print("path" + file)


app = QApplication(sys.argv)
layout = QVBoxLayout()
window = QWidget()


def main():
    connect()
    window.setWindowTitle('File Explorer Upload')
    window.resize(500, 600)
    title_label = QLabel("File Manager")
    title_label.setAlignment(Qt.AlignHCenter)
    title_label.setStyleSheet("font-size: 24px; font-weight: bold;")
    layout.addWidget(title_label)
    window.setLayout(layout)
    upload_b = QPushButton('Upload File', window)
    upload_b.move(300, 100)
    upload_b.clicked.connect(upload)
    choose_b = QPushButton('Choose File', window)
    choose_b.move(100, 100)
    choose_b.clicked.connect(choose)
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()

if __name__ == "__main__":
    main()
