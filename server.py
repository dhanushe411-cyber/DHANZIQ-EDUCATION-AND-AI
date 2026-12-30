"""
DHANZIQ Local Database Server (Zero External Dependencies)
Uses Python built-in http.server + sqlite3 to store user login info locally
inside:  d:\\College Project\\data\\dhanziq.db

Endpoints:
  GET    /api/health        -> check DB connection & user count
  POST   /api/login         -> save Name, E-Mail, Phone, Address, Like Subject (NO password)
  GET    /api/users         -> fetch all stored users from SQLite
  DELETE /api/users/<id>    -> delete a user row by ID
  GET    /api/export        -> download all stored users as CSV
"""

import csv
import io
import json
import os
import re
import sqlite3
from datetime import datetime
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
DB_PATH = os.path.join(DATA_DIR, "dhanziq.db")
PORT = int(os.environ.get("DHANZIQ_PORT", "8000"))


def init_db():
    os.makedirs(DATA_DIR, exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                phone TEXT NOT NULL,
                address TEXT NOT NULL,
                like_subject TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS commands (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT,
                subject TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.commit()


def dict_row(cursor, row):
    return {col[0]: row[idx] for idx, col in enumerate(cursor.description)}


class DhanziqHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def _send_json(self, code, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/health":
            with sqlite3.connect(DB_PATH) as conn:
                count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
            return self._send_json(200, {
                "ok": True,
                "database": "data/dhanziq.db",
                "count": count
            })

        if parsed.path == "/api/users":
            with sqlite3.connect(DB_PATH) as conn:
                conn.row_factory = dict_row
                rows = conn.execute(
                    "SELECT id, name, email, phone, address, like_subject, created_at FROM users ORDER BY id DESC"
                ).fetchall()
            return self._send_json(200, {"ok": True, "database": "data/dhanziq.db", "users": rows})

        if parsed.path == "/api/commands":
            with sqlite3.connect(DB_PATH) as conn:
                conn.row_factory = dict_row
                rows = conn.execute(
                    "SELECT id, name, email, subject, message, created_at FROM commands ORDER BY id DESC"
                ).fetchall()
            return self._send_json(200, {"ok": True, "commands": rows})

        if parsed.path == "/api/export":
            with sqlite3.connect(DB_PATH) as conn:
                conn.row_factory = dict_row
                rows = conn.execute(
                    "SELECT id, name, email, phone, address, like_subject, created_at FROM users ORDER BY id ASC"
                ).fetchall()
            buf = io.StringIO()
            writer = csv.writer(buf)
            writer.writerow(["ID", "Name", "E-Mail", "Phone", "Address", "Like Subject", "Login Time"])
            for r in rows:
                writer.writerow([r["id"], r["name"], r["email"], r["phone"], r["address"], r["like_subject"], r["created_at"]])
            data = ("\ufeff" + buf.getvalue()).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/csv; charset=utf-8")
            self.send_header("Content-Disposition", 'attachment; filename="dhanziq_users.csv"')
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return

        return super().do_GET()

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/command":
            try:
                length = int(self.headers.get("Content-Length", "0"))
                raw = self.rfile.read(length).decode("utf-8")
                payload = json.loads(raw) if raw else {}
            except Exception:
                return self._send_json(400, {"ok": False, "error": "Invalid JSON body"})
            name = str(payload.get("name", "")).strip()
            email = str(payload.get("email", "")).strip()
            subject = str(payload.get("subject", "DHANZIQ User Command")).strip() or "DHANZIQ User Command"
            message = str(payload.get("message", "")).strip()
            if not name or not message:
                return self._send_json(400, {"ok": False, "error": "Name and message are required."})
            created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with sqlite3.connect(DB_PATH) as conn:
                cur = conn.execute(
                    "INSERT INTO commands (name, email, subject, message, created_at) VALUES (?, ?, ?, ?, ?)",
                    (name, email, subject, message, created_at),
                )
                conn.commit()
                cmd_id = cur.lastrowid
            return self._send_json(201, {"ok": True, "id": cmd_id, "created_at": created_at})

        if parsed.path != "/api/login":
            return self._send_json(404, {"ok": False, "error": "Not found"})

        try:
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length).decode("utf-8")
            payload = json.loads(raw) if raw else {}
        except Exception:
            return self._send_json(400, {"ok": False, "error": "Invalid JSON body"})

        name = str(payload.get("name", "")).strip()
        email = str(payload.get("email", "")).strip()
        phone = str(payload.get("phone", "")).strip()
        address = str(payload.get("address", "")).strip()
        like_subject = str(payload.get("like_subject", "")).strip()

        if not name or not email or not phone or not address or not like_subject:
            return self._send_json(400, {"ok": False, "error": "All 5 fields are required."})
        if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
            return self._send_json(400, {"ok": False, "error": "Please enter a valid E-Mail address."})
        digits = re.sub(r"\D", "", phone)
        if len(digits) < 7 or len(digits) > 15:
            return self._send_json(400, {"ok": False, "error": "Please enter a valid phone number."})

        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with sqlite3.connect(DB_PATH) as conn:
            cur = conn.execute(
                "INSERT INTO users (name, email, phone, address, like_subject, created_at) VALUES (?, ?, ?, ?, ?, ?)",
                (name, email, phone, address, like_subject, created_at),
            )
            conn.commit()
            user_id = cur.lastrowid

        user = {
            "id": user_id,
            "name": name,
            "email": email,
            "phone": phone,
            "address": address,
            "like_subject": like_subject,
            "created_at": created_at,
        }
        return self._send_json(201, {"ok": True, "database": "data/dhanziq.db", "user": user})

    def do_DELETE(self):
        parsed = urlparse(self.path)
        m = re.match(r"^/api/users/(\d+)$", parsed.path)
        if not m:
            return self._send_json(404, {"ok": False, "error": "Not found"})
        user_id = int(m.group(1))
        with sqlite3.connect(DB_PATH) as conn:
            cur = conn.execute("DELETE FROM users WHERE id = ?", (user_id,))
            conn.commit()
        return self._send_json(200, {"ok": True, "deleted": cur.rowcount})


def main():
    init_db()
    server = ThreadingHTTPServer(("127.0.0.1", PORT), DhanziqHandler)
    print(f"DHANZIQ Server running at http://localhost:{PORT}")
    print(f"SQLite Database stored at: {DB_PATH}")
    print("Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
