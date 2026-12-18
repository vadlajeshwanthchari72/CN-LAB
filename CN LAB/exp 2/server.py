import socket

# Create a TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Allow immediate port reuse after restarting the server
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# Server IP address and port number
HOST = "127.0.0.1"
PORT = 5000

# Bind socket to address
server_socket.bind((HOST, PORT))

# Listen for client connections
server_socket.listen(5)
print("DNS Server is running...")
print("Waiting for client connection...")

while True:
    # Accept client connection
    client_socket, address = server_socket.accept()
    print("Connected to:", address)

    try:
        # Receive domain name from client
        domain = client_socket.recv(1024).decode().strip()
        if not domain:
            continue
        print("Received domain:", domain)

        # Resolve domain name into IPv4 addresses
        ip_addresses = socket.gethostbyname_ex(domain)[2]

        if ip_addresses:
            response = "IP Address(es): " + ", ".join(ip_addresses)
        else:
            response = "No IP address found."

    except socket.gaierror:
        response = "Error: Domain name could not be resolved."
    except UnicodeDecodeError:
        response = "Error: Invalid query received."
    except Exception as e:
        response = f"Error: {e}"

    try:
        # Send result to client
        client_socket.sendall(response.encode())
        print("Response sent:", response)
    finally:
        # Ensure client connection always closes
        client_socket.close()