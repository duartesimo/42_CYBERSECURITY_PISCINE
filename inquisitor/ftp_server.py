from pyftpdlib.authorizers import DummyAuthorizer
from pyftpdlib.handlers import FTPHandler
from pyftpdlib.servers import FTPServer
from pathlib import Path

def main():
    path = Path("/tmp/ftp")
    path.mkdir(exist_ok=True)

    authorizer = DummyAuthorizer()
    authorizer.add_user("student", "password", str(path), perm="elr")

    handler = FTPHandler
    handler.authorizer = authorizer

    server = FTPServer(("0.0.0.0", 21), handler)
    server.serve_forever()


if __name__ == "__main__":
    main()
