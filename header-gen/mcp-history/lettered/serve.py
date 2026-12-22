"""note の見出し画像差し替え用の一時配信サーバー。

127.0.0.1 のみで待ち受け、このフォルダの PNG だけを返し、40分後に自動終了する。
"""
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HOST, PORT = "127.0.0.1", 8765
LIFETIME_SEC = 40 * 60


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Private-Network", "true")
        super().end_headers()

    def send_head(self):
        # GET / HEAD 共通の入口。PNG 以外(一覧やこのスクリプト)は返さない
        if not self.path.split("?", 1)[0].endswith(".png"):
            self.send_error(404)
            return None
        return super().send_head()

    def do_OPTIONS(self):
        self.send_response(204)
        self.end_headers()


class Server(ThreadingHTTPServer):
    allow_reuse_address = False  # Windows で同じポートの二重起動を防ぐ
    daemon_threads = True


if __name__ == "__main__":
    with Server((HOST, PORT), Handler) as server:
        timer = threading.Timer(LIFETIME_SEC, server.shutdown)
        timer.daemon = True
        timer.start()
        print(f"serving {ROOT} on http://{HOST}:{PORT}", flush=True)
        server.serve_forever()
    print("stopped", flush=True)
