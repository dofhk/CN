import socket

def web_client(host):
    s = socket.socket()
    s.connect((host, 80))
    s.send(f"GET / HTTP/1.1\r\nHost: {host}\r\n\r\n".encode())

    while True:
        data = s.recv(4096)
        if not data:
            break
        print(data.decode(), end="")

    s.close()

web_client("example.com")