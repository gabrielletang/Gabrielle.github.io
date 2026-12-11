# Tiny browser server for one playtest session. Usage: server.py PORT SESSION_ID
import sys, os, json, time
from http.server import HTTPServer, BaseHTTPRequestHandler
from playwright.sync_api import sync_playwright
port=int(sys.argv[1]); sid=sys.argv[2]
d=f"/home/claude/sessions/{sid}"; os.makedirs(d,exist_ok=True)
px=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
pw=sync_playwright().start()
br=pw.chromium.launch(proxy={'server':px} if px else None,args=['--ignore-certificate-errors'])
ctx=br.new_context(viewport={'width':800,'height':700}); pg=ctx.new_page()
n=[0]; log=open(f"{d}/actions.log","a")
def shot():
    n[0]+=1; p=f"{d}/shot_{n[0]:03d}.png"; pg.screenshot(path=p); return p
class H(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def do_POST(self):
        a=json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        c=a.get('cmd'); out={}
        try:
            if c=='open': pg.goto(a['url'],wait_until='networkidle'); time.sleep(1)
            elif c=='click': pg.mouse.click(a['x'],a['y']); time.sleep(a.get('wait',0.8))
            elif c=='key': 
                for k in a['keys'].split(): pg.keyboard.press(k); time.sleep(0.25)
                time.sleep(0.5)
            elif c=='type': pg.keyboard.type(a['text']); time.sleep(0.5)
            elif c=='scroll': pg.mouse.wheel(0,a['dy']); time.sleep(0.6)
            elif c=='wait': time.sleep(min(float(a['s']),10))
            elif c=='shot': pass
            elif c=='quit':
                log.write(f"{time.strftime('%H:%M:%S')} quit\n"); log.flush()
                self.send_response(200); self.end_headers(); self.wfile.write(b'{"ok":1}')
                os._exit(0)
            out['screenshot']=shot()
            log.write(f"{time.strftime('%H:%M:%S')} {json.dumps(a)} -> {out['screenshot']}\n"); log.flush()
        except Exception as e:
            out['error']=str(e)[:300]
        self.send_response(200); self.end_headers(); self.wfile.write(json.dumps(out).encode())
HTTPServer(('127.0.0.1',port),H).serve_forever()
