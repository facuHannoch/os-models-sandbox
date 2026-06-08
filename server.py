import http.server
import socketserver

class SimpleHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self, connection):
        if self.path == '/health':
            self.send_response('200 OK')
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            self.wfile.write(b'ok')
        else:
            self.send_response('404 Not Found')
            self.end_headers()
            self.wfile.write(b'Not Found')

if __name__ == "__main__":
    with socketserver.TCPServer(('', 8080), SimpleHandler) as httpd:
        print("Serving HTTP on port 8080...")
        httpd.serve_forever()