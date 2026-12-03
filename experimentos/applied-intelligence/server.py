import base64,json,webbrowser
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Timer
from engine import pose,inspect_pixels,production
class Handler(BaseHTTPRequestHandler):
    def valid(self):
        h="127.0.0.1:"+str(self.server.server_port)
        return self.headers.get("Host")==h and self.headers.get("Origin") in (None,"http://"+h)
    def send(self,obj,status=200):
        b=json.dumps(obj,allow_nan=False).encode()
        self.send_response(status);self.send_header("Content-Type","application/json");self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
    def do_GET(self):
        if not self.valid() or self.path!="/":return self.send({"error":"Nao encontrado"},404)
        b=Path(__file__).with_name("index.html").read_bytes()
        self.send_response(200);self.send_header("Content-Type","text/html; charset=utf-8");self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
    def do_POST(self):
        if not self.valid():return self.send({"error":"Origem invalida"},403)
        try:
            n=int(self.headers.get("Content-Length","0"))
            if not 0<n<2000000:raise ValueError("Tamanho invalido")
            j=json.loads(self.rfile.read(n))
            if self.path=="/pose":result=pose(j["points"],j["mode"])
            elif self.path=="/pixels":result=inspect_pixels(int(j["width"]),int(j["height"]),base64.b64decode(j["rgb"],validate=True))
            elif self.path=="/production":result=production(j["total"],j["rejected"],j["seconds"])
            else:return self.send({"error":"Nao encontrado"},404)
            self.send(result)
        except Exception as e:self.send({"error":str(e)},400)
if __name__=="__main__":
    s=ThreadingHTTPServer(("127.0.0.1",0),Handler);u=f"http://127.0.0.1:{s.server_port}/";print(u,flush=True);Timer(.3,lambda:webbrowser.open(u)).start()
    try:s.serve_forever()
    except KeyboardInterrupt:pass
    finally:s.server_close()
