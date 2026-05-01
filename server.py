import socket
import threading
from cryptography.fernet import Fernet

FERNET_KEY = b"r7eERj6U4XJtS0R8FPq-9odUIDnoRpi5SUvxwHU5Op8="
cipher = Fernet(FERNET_KEY)

clients = []

def broadcast(msg: bytes):
    for c in clients:
        try:
            c.send(msg)
        except:
            pass

def handle_client(client):
    while True:
        try:
            msg = client.recv(4096)
            if not msg:
                break
            broadcast(msg)
        except:
            break
    if client in clients:
        clients.remove(client)
        client.close()

def run_server(host="0.0.0.0", port=5555):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((host, port))
    server.listen()
    print(f"Server listening on {host}:{port}")
    while True:
        client, addr = server.accept()
        clients.append(client)
        threading.Thread(target=handle_client, args=(client,), daemon=True).start()

if __name__ == "__main__":
    run_server(port=5555)
