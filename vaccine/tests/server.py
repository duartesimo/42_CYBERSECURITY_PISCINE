from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import argparse
import json
import sqlite3
import mysql.connector


# Parse server arguments
def parse_arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument("--db", choices=["sqlite", "mysql"], default="sqlite")
    return parser.parse_args()


# Connect to database
def connect_database():
    if args.db == "sqlite":
        return sqlite3.connect("tests/database.db")

    return mysql.connector.connect(
        host="127.0.0.1",
        user="student",
        password="studentpassword",
        database="vaccine_db"
    )


# Find user by ID
def find_user(user_id):
    connection = connect_database()
    cursor = connection.cursor()

    if args.db == "sqlite":
        query = "SELECT id, username, email FROM users WHERE id = ?"
    else:
        query = "SELECT id, username, email FROM users WHERE id = %s"

    try:
        cursor.execute(query, (user_id,))
        return cursor.fetchone()
    finally:
        cursor.close()
        connection.close()


class TestServer(BaseHTTPRequestHandler):

    # Send JSON response
    def send_json(self, data, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    # Handle database request
    def handle_parameters(self, params):
        if "id" not in params:
            self.send_json({"error": "Missing id"}, 400)
            return

        user_id = params["id"][0]

        try:
            user = find_user(user_id)
        except (sqlite3.Error, mysql.connector.Error):
            self.send_json({"error": "Database error"}, 500)
            return

        if user is None:
            self.send_json({"error": "User not found"}, 404)
            return

        self.send_json({
            "id": user[0],
            "username": user[1],
            "email": user[2]
        })

    # Handle GET request
    def do_GET(self):
        params = parse_qs(urlparse(self.path).query)
        self.handle_parameters(params)

    # Handle POST request
    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode()
        params = parse_qs(body)
        self.handle_parameters(params)


# Start local HTTP server
args = parse_arguments()
server = HTTPServer(("127.0.0.1", 8000), TestServer)

print(f"Database: {args.db}")
print("Test server running on http://127.0.0.1:8000")

server.serve_forever()
