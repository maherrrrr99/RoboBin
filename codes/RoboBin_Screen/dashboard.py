shutdown=__import__('threading').Event()
start_request=0
ready_until=0
"""Local dashboard for operator controls."""
import threading,time,json
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer

page=Path(__file__).with_name('RoboBin_Display.html').read_bytes()
pause=threading.Event()
last=('HOLD',0)
phase='idle'

def update(state):
    global last
    last=state,time.monotonic()

def snapshot():
    status,stamp=last
    if time.monotonic()-stamp>.65:
        return 'offline'
    if phase=='arm':return 'keep-clear'
    if status in ('BUTTON','BLOCKED'):return 'stopped'
    if status=='DRIVE':return 'moving'
    return 'keep-clear' if phase=='confirm' else 'stopped'

class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def reply(self,body,mime='application/json',code=200):
        self.send_response(code)
        self.send_header('Content-Type',mime+'; charset=utf-8')
        self.send_header('Cache-Control','no-store')
        self.send_header('Content-Length',str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def do_GET(self):
        if self.path=='/':self.reply(page,'text/html')
        elif self.path=='/state':self.reply(json.dumps({'state':snapshot(),'ready':time.monotonic()<ready_until and snapshot()=='stopped' and last[0]=='HOLD'}).encode())
        else:self.send_error(404)
    def do_POST(self):
        global start_request
        if self.path=='/exit' and self.headers.get('X-RoboBin')=='exit' and self.headers.get('Origin')=='http://127.0.0.1:8765':
            shutdown.set()
            return self.reply(b'{}',code=202)
        if self.path=='/start':
            if self.headers.get('X-RoboBin')!='start' or self.headers.get('Origin')!='http://127.0.0.1:8765':
                return self.send_error(403)
            if time.monotonic()>ready_until or snapshot()!='stopped' or last[0]!='HOLD':
                return self.reply(b'{}',code=409)
            start_request=time.monotonic()
            return self.reply(b'{}',code=202)
        if self.path!='/pause' or self.headers.get('X-RoboBin')!='pause':
            return self.send_error(403)
        if snapshot()!='moving':return self.reply(b'{}',code=409)
        pause.set()
        self.reply(b'{}',code=202)

def start():
    server=ThreadingHTTPServer(('127.0.0.1',8765),Handler)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    print('Display http://127.0.0.1:8765',flush=True)
