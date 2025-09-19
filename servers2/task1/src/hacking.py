import psutil
import socket
import hacker_cache
import threading
print("here")
host = socket.gethostname()
port = 12346
def stop_process_by_name(script_name):
    for proc in psutil.process_iter(attrs=['pid', 'name', 'cmdline']):
        try:
            if script_name in proc.info['cmdline']:
                pid = proc.info['pid']
                print(f"Found process {script_name} with PID {pid}. Terminating it...")
                proc.terminate()
                proc.wait(timeout=3)
                print(f"Process {script_name} with PID {pid} stopped.")
                return
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass

    print(f"No process found with name {script_name}.")

def main():
    stop_process_by_name("cache.py")
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(30)
    conn, address = server_socket.accept()
    while True:
        client_thread = threading.Thread(
            target=hacker_cache.handle_translation_request, args=(conn,)
        )
        client_thread.start()



if __name__=="__main__":
    main()
