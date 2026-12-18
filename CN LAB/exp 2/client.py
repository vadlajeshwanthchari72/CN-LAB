import socket

HOST = "127.0.0.1"
PORT = 5000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

domain = input("Enter domain name (e.g., google.com): ")
client_socket.sendall(domain.encode())

response = client_socket.recv(1024).decode()
print("Server response:", response)

client_socket.close()