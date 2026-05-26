class TcpServer:
    def __init__(self):
        self.files = {
            "sample.txt": "This is a sample file on the server"
        }
        self.SEPARATOR = "<SEPARATOR>"

    def handle_command(self, command):
        parts = command.split(self.SEPARATOR)
        action = parts[0]
        if action == "UPLOAD":
            filename = parts[1]
            content = parts[2]
            self.files[filename] = content
            return "UPLOAD SUCCESS"
        elif action == "DOWNLOAD":
            filename = parts[1]
            if filename in self.files:
                return f"FOUND{self.SEPARATOR}{self.files[filename]}"
            else:
                return "NOT-FOUND"

class TcpClient:
    def __init__(self, server):
        self.server = server
        self.SEPARATOR = "<SEPARATOR>"

    def upload(self, filename, content):
        command = f"UPLOAD{self.SEPARATOR}{filename}{self.SEPARATOR}{content}"
        response = self.server.handle_command(command)
        print(f"[CLIENT] UPLOAD: {response}")

    def download(self, filename):
        command = f"DOWNLOAD{self.SEPARATOR}{filename}"
        response = self.server.handle_command(command)
        if response.startswith("FOUND"):
            content = response.split(self.SEPARATOR)[1]
            print(f"[CLIENT] Downloaded '{filename}': {content}")
        else:
            print(f"[CLIENT] Downloaded '{filename}': File not found")

def main():
    print("TCP File Transfer")
    server = TcpServer()
    client = TcpClient(server)
    client.upload("notes.txt", "These are some of class notes")
    client.download("sample.txt")
    client.download("notes.txt")

if __name__ == "__main__":
    main()