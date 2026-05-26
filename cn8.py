#server code
import socket

HOST = '127.0.0.1'
PORT = 8080

def handle_request(request):
    lines = request.splitlines()
    if not lines:
        return ""
    
    request_line = lines[0]
    parts = request_line.split()
    if len(parts) < 2:
        return ""
        
    method, path = parts[0], parts[1]
    if method == "GET" and path == "/hello":
        body = "Hello, world!"
        response = (
            "HTTP/1.0 200 OK\r\n"
            f"Content-Length: {len(body)}\r\n"
            "\r\n"
            f"{body}"
        )
    else:
        body = "404 Not Found"
        response = (
            "HTTP/1.0 404 NOT FOUND\r\n"
            f"Content-Length: {len(body)}\r\n"
            "\r\n"
            f"{body}"
        )
    return response

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.bind((HOST, PORT))
    server_socket.listen()
    print(f"Server listening on {HOST}:{PORT}")
    while True:
        conn, addr = server_socket.accept()
        with conn:
            print(f"Connected by {addr}")
            data = conn.recv(1024).decode()
            if not data:
                break
            print(f"Received Request:\n{data}")
            response = handle_request(data)
            conn.sendall(response.encode())


'''client code
import socket

HOST = '127.0.0.1'
PORT = 8080
request = "GET /hello HTTP/1.0\r\n\r\n"

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
    client_socket.connect((HOST, PORT))
    client_socket.sendall(request.encode())
    response = client_socket.recv(4096).decode()
    print(f"Received response:\n{response}")
'''