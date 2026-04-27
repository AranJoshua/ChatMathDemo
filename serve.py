"""
ChatMath demo server — run this instead of VS Code Live Server.

    python serve.py

Then open:  http://localhost:5500/login.html
"""

import http.server, os, mimetypes

PORT = 5500

mimetypes.add_type("video/mp4", ".mp4")
mimetypes.add_type("text/javascript", ".js")

class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass   # suppress noisy request logs

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    print(f"✅  ChatMath server running → http://localhost:{PORT}/login.html")
    print("    Press Ctrl+C to stop.\n")
    with http.server.HTTPServer(("", PORT), Handler) as httpd:
        httpd.serve_forever()
