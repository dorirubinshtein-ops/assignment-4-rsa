import socket
import json
import os
import shutil
import stat

LISTENING_PORT = 12345
SERVER_ADDRESS = "127.0.0.1"
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
files = {}


def connect():
    server_socket.bind((socket.gethostname(), LISTENING_PORT))
    server_socket.listen(5)
    conn, add = server_socket.accept()
    print(f"con from: {add}")
    while True:
        msg = json.loads(conn.recv(1024).decode())
        work(conn, msg)


def work(conn, msg: dict):
    print(f"work " + msg["command"])
    if msg["command"] == "upload":
        if msg["size"] > 16000000:
            print("too big")
            conn.send("too big".encode())
            return
        file = msg["filename"]
        if file == "":
            print("nothing")
            conn.send("nothing".encode())
            return
        if len(files) > 2:
            print("too many")
            conn.send("too many".encode())
            return
        if file in files:
            conn.send("exists!".encode())
            return
        fname = os.path.basename(file)

        # Get the parent directory of the script
        script_dir = os.path.dirname(os.path.abspath(__file__))
        parent_dir = os.path.dirname(script_dir)

        # Define the 'src' folder path (sibling to script directory)
        target_folder = os.path.join(parent_dir, "src\\files")
        # Add this line to register the uploaded file
        files[fname] = os.path.join(target_folder, fname)

        # Make sure the folder exists
        if not os.path.exists(target_folder):
            os.makedirs(target_folder)
        # Full destination path
        destination = os.path.join(target_folder, fname)

        # Copy the file
        shutil.copy(file, destination)
        conn.send("all_good".encode())
        # Store reference and update UI
        print(f"Uploaded and saved to {destination}")
    elif msg["command"] == "list":
        conn.send(json.dumps(files).encode())
    elif msg["command"] == "delete":
        filename = msg.get("filename", "")
        if filename:
            script_dir = os.path.dirname(os.path.abspath(__file__))
            parent_dir = os.path.dirname(script_dir)
            target_folder = os.path.join(parent_dir, "src", "files")  # ✅ Cross-platform
            file_path = os.path.join(target_folder, filename)

            if os.path.exists(file_path):
                os.chmod(file_path, stat.S_IWRITE)  # ✅ Make sure it's writable
                os.remove(file_path)  # ✅ This deletes the file physically
                files.pop(filename, None)
                conn.send("deleted".encode())
                print(f"✅ Deleted file: {file_path}")
            else:
                conn.send("not_found".encode())
                print(f"❌ File not found: {file_path}")
        else:
            conn.send("invalid_filename".encode())
    elif msg["command"] == "download":
        filename = msg["filename"]
        if filename == "":
            print("nothing")
            conn.send("nothing".encode())
            return

        # Get server files folder
        script_dir = os.path.dirname(os.path.abspath(__file__))
        parent_dir = os.path.dirname(script_dir)
        files_folder = os.path.join(parent_dir, "src", "files")

        source_path = os.path.join(files_folder, filename)
        if not os.path.exists(source_path):
            print("File does not exist on server.")
            conn.send("not_found".encode())
            return

        downloads_folder = r"C:\Users\USER\Downloads"
        if not os.path.exists(downloads_folder):
            os.makedirs(downloads_folder)

        destination_path = os.path.join(downloads_folder, filename)

        # Now safe to copy
        shutil.copy(source_path, destination_path)

        files[filename] = destination_path

        conn.send("all_good".encode())
        print(f"Copied {filename} from server files folder to Downloads at {destination_path}")


def main():
    connect()


if __name__ == "__main__":
    main()
