
import socket
import os

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = '127.0.0.1'
port = 12345

server.bind((host, port))
server.listen(1)

print("Server is waiting for client...")

conn, addr = server.accept()
print("Connected to:", addr)

filename = conn.recv(1024).decode()

if os.path.isfile(filename):
    with open(filename, 'rb') as file:
        data = file.read()

    conn.sendall(b"FILE_FOUND\n" + data)
    print("File sent successfully")
else:
    conn.sendall(b"FILE_NOT_FOUND\n")
    print("File not found")

conn.close()
server.close()
