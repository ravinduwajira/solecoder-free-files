# Chapter 31: Speaking the web: HTTP

import http.server, threading, http.client

class Shop(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        ok = self.path == "/photos"
        self.send_response(200 if ok else 404)
        self.end_headers()
        self.wfile.write(b"Hello, Grandma!" if ok
                         else b"Nothing here")
    def log_message(self, *a): pass

web = http.server.HTTPServer(("localhost", 0), Shop)
address = web.server_address
threading.Thread(target=web.serve_forever,
                 daemon=True).start()

for page in ["/photos", "/dragons"]:
    c = http.client.HTTPConnection(*address)
    c.request("GET", page)
    r = c.getresponse()
    print(page, r.status, r.reason, r.read().decode())
