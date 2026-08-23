"""確認用のローカルサーバー。

素の http.server だと編集しても古い版が返り続けるので、
キャッシュを無効にするヘッダを付けて配信する。
"""
import functools
import http.server
import socketserver

ROOT = '/Users/crosshair/Desktop/trame'
PORT = 4173


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
  def end_headers(self):
    self.send_header('Cache-Control', 'no-store, must-revalidate')
    self.send_header('Pragma', 'no-cache')
    self.send_header('Expires', '0')
    super().end_headers()

  def log_message(self, fmt, *args):
    pass


if __name__ == '__main__':
  handler = functools.partial(NoCacheHandler, directory=ROOT)
  socketserver.TCPServer.allow_reuse_address = True
  with socketserver.TCPServer(('127.0.0.1', PORT), handler) as httpd:
    print(f'serving {ROOT} on http://127.0.0.1:{PORT}')
    httpd.serve_forever()
