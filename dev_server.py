import argparse
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse
from render_site import load_config, render_page


class FrontlineDevHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path.strip('/')
        cfg = load_config()

        if path == '' or path == 'index.html':
            html = render_page(None, cfg)
            self._send_html(html)
            return

        slug = path[:-len('/index.html')] if path.endswith('/index.html') else path
        slug = slug.strip('/')
        matched = any(p['slug'].lower() == slug.lower() for p in cfg['pages'])
        if not matched:
            self.send_response(404)
            self.send_header('Content-Type', 'text/plain; charset=utf-8')
            self.end_headers()
            self.wfile.write(f'Not found: /{slug}/'.encode('utf-8'))
            return

        html = render_page(slug, cfg)
        self._send_html(html)

    def _send_html(self, html):
        data = html.encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(data)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(data)


def bind_server(start_port):
    for port in range(start_port, start_port + 20):
        try:
            return HTTPServer(('127.0.0.1', port), FrontlineDevHandler), port
        except OSError:
            continue
    return HTTPServer(('127.0.0.1', 0), FrontlineDevHandler), None


def main():
    parser = argparse.ArgumentParser(description='Frontline ComicFury-native local dev server')
    parser.add_argument('--port', type=int, default=8080)
    parser.add_argument('--open', action='store_true', help='Open browser once server is listening')
    parser.add_argument('--path', default='/', help='Initial path to open when --open is used')
    args = parser.parse_args()

    server, bound_port = bind_server(args.port)
    actual_port = bound_port or server.server_address[1]
    init_path = args.path if args.path.startswith('/') else '/' + args.path
    url = f'http://localhost:{actual_port}{init_path}'
    print(f'Serving Frontline live from layout/ + apps/ at http://localhost:{actual_port}')
    if args.open:
        threading.Timer(0.4, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\nStopped.')


if __name__ == '__main__':
    main()
