from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json
import sqlite3

# Find user by ID
def find_user(user_id):
    connection = sqlite3.connect("tests/database.db")
    cursor = connection.cursor()

    cursor.execute(
        "SELECT id, username, email FROM users WHERE id = ?",
        (user_id,)
    )

    user = cursor.fetchone()
    connection.close()

    return user

class TestServer(BaseHTTPRequestHandler):

    # Send JSON response
    def send_json(self, data):
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    # Handle GET request
    def do_GET(self):
        params = parse_qs(urlparse(self.path).query)

        if "id" not in params:
            self.send_json({"error": "Missing id"})
            return

        user_id = params["id"][0]
        user = find_user(user_id)

        if user is None:
            self.send_json({"error": "User not found"})
            return

        self.send_json({
            "id": user[0],
            "username": user[1],
            "email": user[2]
        })

    # Handle POST request
    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode()
        params = parse_qs(body)

        self.send_json({
            "method": "POST",
            "parameters": params
        })


# Start local HTTP server
server = HTTPServer(("127.0.0.1", 8000), TestServer)
print("Test server running on http://127.0.0.1:8000")
server.serve_forever()
