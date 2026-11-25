
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = '127.0.0.1'
port = 12345

client.connect((host, port))

filename = input("Enter the filename: ")

client.send(filename.encode())

data = b''

while True:
    chunk = client.recv(1024)
    if not chunk:
        break
    data += chunk

if data.startswith(b"FILE_FOUND\n"):
    content = data[len(b"FILE_FOUND\n"):]

    print("\nFile contents:")
    print(content.decode(errors='replace'))

elif data.startswith(b"FILE_NOT_FOUND\n"):
    print("File not found on server.")

client.close()
