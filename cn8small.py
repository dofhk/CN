#server-code

import socket

HOST, PORT = '127.0.0.1', 8080

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(f"Server listening on {HOST}:{PORT}")

    conn, addr = s.accept()
    with conn:
        print("Connected by", addr)
        req = conn.recv(1024).decode()
        print("Received request:\n", req)

        body = "Hello, World!" if req.startswith("GET /hello") else "404 Not Found"

        code = "200 OK" if body != "404 Not Found" else "404 NOT FOUND"

        res = f"HTTP/1.0 {code}\r\nContent-Length:{len(body)}\r\n\r\n{body}"
        conn.sendall(res.encode())


#client-code

import socket

HOST, PORT = '127.0.0.1', 8080

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as c:
    c.connect((HOST, PORT))
    c.sendall(b"GET /hello HTTP/1.0")
    print(c.recv(1024).decode())