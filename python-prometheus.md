* https://oreil.ly/-IbFJ
```
pip install prometheus_client
```

```
import http.server
from prometheus_client import start_http_server
class MyHandler(http.server.BaseHTTPRequestHandler):
  def do_GET(self):
    self.send_response(200)
    self.end_headers()
    self.wfile.write(b"Hello World")
if __name__ == "__main__":
  start_http_server(8000)
  server = http.server.HTTPServer(('localhost', 8001), MyHandler)
  server.serve_forever()
```

prometheus.yml to scrape http://localhost:8000/metrics
```
global:
  scrape_interval: 10s
scrape_configs:
  - job_name: example
    static_configs:
    - targets:
      - localhost:8000
```

#### Counter
Counters track either the number or size of events. They are mainly used to track
how often a particular code path is executed.

REQUESTS tracks the number of Hello Worlds returned
```
from prometheus_client import Counter
REQUESTS = Counter('hello_worlds_total','Hello Worlds requested.')
class MyHandler(http.server.BaseHTTPRequestHandler):
  def do_GET(self):
    REQUESTS.inc()
    self.send_response(200)
    self.end_headers()
    self.wfile.write(b"Hello World")
```