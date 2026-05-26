class Server:
    def __init__(self):
        self.files = {"sample.txt":"This is a sample file on the server"}

    def handle(self, cmd):
        p = cmd.split("|")
        if p[0] == "UPLOAD":
            self.files[p[1]] = p[2]
            return "UPLOAD_SUCCESS"

        if p[0] == "DOWNLOAD":
            return self.files.get(p[1], "NOT_FOUND")

class Client:
    def __init__(self, s):
        self.s = s

    def upload(self, f, c):
        print("[CLIENT] Upload:", self.s.handle(f"UPLOAD|{f}|{c}"))

    def download(self, f):
        print(f"[CLIENT] Download {f}:", self.s.handle(f"DOWNLOAD|{f}"))

s = Server()
c = Client(s)

print("=== TCP File Transfer ===")
c.upload("notes.txt","These are some class notes")
c.download("sample.txt")
c.download("notes.txt")