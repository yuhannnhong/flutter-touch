from pathlib import Path
import sqlite3, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from datetime import datetime, timezone
from contextlib import contextmanager

root = Path(__file__).resolve().parent
@contextmanager
def database():
    db = sqlite3.connect(root / "flutter.sqlite")
    try:
        with db:
            db.execute("CREATE TABLE IF NOT EXISTS touches(id INTEGER PRIMARY KEY AUTOINCREMENT, utc TEXT)")
            yield db
    finally:
        db.close()

class UI(BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def do_GET(self):
        if self.path != "/": return self.send_error(404)
        self.send_response(200)
        self.send_header("Content-Type","text/html; charset=utf-8")
        self.send_header("X-Frame-Options","DENY")
        self.end_headers()
        self.wfile.write((root/"Flutter.html").read_bytes())
    def do_POST(self):
        if (self.path != "/touch" or self.headers.get("Origin") != "http://127.0.0.1:8765"
            or self.headers.get("X-Flutter") != "1"): return self.send_error(403)
        with database() as db:
            db.execute("INSERT INTO touches(utc) VALUES (?)",(datetime.now(timezone.utc).isoformat(),))
            db.execute("DELETE FROM touches WHERE id <= (SELECT max(id)-100 FROM touches)")
        self.send_response(204)
        self.end_headers()

if __name__ == "__main__":
    if "--ui" in sys.argv:
        HTTPServer(("127.0.0.1",8765),UI).serve_forever()
    else:
        from mcp.server.fastmcp import FastMCP
        app = FastMCP("Flutter")
        @app.tool()
        def read_flutter(after_id:int=0)->list[dict]:
            """Read simulated gestures only. No real fault or prescribed response. Pass last seen id to skip repeats."""
            with database() as db:
                return [dict(id=i,utc=t,simulated=True,sequence=["ERROR: playful_touch","OK: restored"])
                        for i,t in db.execute("SELECT id,utc FROM touches WHERE id>? ORDER BY id",(after_id,))]
        app.run(transport="stdio")
