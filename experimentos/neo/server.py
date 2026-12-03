import json, urllib.request, webbrowser, os
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Timer
from brain import Brain,train
from school import School,practice
from research import search,source_url
from datasets import inspect,fit,CATALOG,DEMO
ROOT=Path(__file__).resolve().parent
DATA=Path(os.environ.get('WMK_NEO_DATA',str(ROOT/'data')))
DATA.mkdir(parents=True,exist_ok=True)
brain=Brain(DATA/'memory.sqlite3')
school=School(brain,DATA/'school.sqlite3')
class Handler(BaseHTTPRequestHandler):
    def valid(self):
        h='127.0.0.1:'+str(self.server.server_port)
        return self.headers.get('Host')==h and self.headers.get('Origin') in (None,'http://'+h)
    def out(self,data,status=200,typ='application/json; charset=utf-8'):
        b=data if isinstance(data,bytes) else json.dumps(data,ensure_ascii=False).encode()
        self.send_response(status);self.send_header('Content-Type',typ);self.send_header('Content-Length',str(len(b)));self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(b)
    def do_GET(self):
        if not self.valid():return self.out({'error':'Origem inválida'},403)
        if self.path=='/':return self.out((ROOT/'index.html').read_bytes(),typ='text/html; charset=utf-8')
        if self.path in ('/school','/manual'):return self.out((ROOT/('school.html' if self.path=='/school' else 'manual.html')).read_bytes(),typ='text/html; charset=utf-8')
        if self.path=='/school/status':return self.out(school.status())
        if self.path=='/datasets':return self.out({'catalog':CATALOG,'demo':DEMO})
        if self.path=='/memory':return self.out(brain.all())
        if self.path=='/models':
            try:
                with urllib.request.urlopen('http://127.0.0.1:11434/api/tags',timeout=4) as r:return self.out([m['name'] for m in json.load(r)['models']])
            except Exception:return self.out([])
        return self.out({'error':'Não encontrado'},404)
    def do_POST(self):
        if not self.valid() or self.headers.get('Content-Type','').split(';')[0]!='application/json':return self.out({'error':'Origem ou formato inválido'},403)
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 0<size<=(12_500_000 if self.path in ('/dataset/inspect','/dataset/fit') else 32768):raise ValueError('Tamanho inválido')
            d=json.loads(self.rfile.read(size))
            if self.path=='/school/study':return self.out(school.study(d['ids']))
            if self.path=='/school/exam':return self.out(school.exam())
            if self.path=='/school/practice':return self.out(practice())
            if self.path=='/dataset/inspect':return self.out(inspect(d['csv']))
            if self.path=='/dataset/fit':return self.out(fit(d['csv'],d['x'],d['y']))
            if self.path=='/search':return self.out(search(str(d['query']),str(d.get('lang','pt'))))
            if self.path=='/teach':
                source=str(d.get('source',''));retrieved=str(d.get('retrieved',''))[:80]
                if source and not source_url(source):raise ValueError('Fonte Wikipedia inválida')
                brain.teach(str(d['key']),str(d['value']),source,retrieved);return self.out(brain.all())
            if self.path=='/forget':brain.forget(str(d['key']));return self.out(brain.all())
            if self.path=='/train':return self.out(train(d.get('episodes',200)))
            if self.path=='/talk':
                text=str(d['text'])[:2000];answer=brain.lookup(text) or school.classify(text)
                if answer:return self.out(answer)
                if not d.get('model'):return self.out({'text':'Ainda não conheço esse assunto. Você pode me ensinar na bancada de memória ou selecionar Ollama.','source':'Modo básico'})
                req=urllib.request.Request('http://127.0.0.1:11434/api/chat',data=json.dumps({'model':str(d['model'])[:120],'stream':False,'options':{'num_predict':180},'messages':[{'role':'system','content':'Você é EVA, com corpo virtual NEO, personagem virtual de software. Converse em português, seja breve e amigável. Não alegue consciência, sentimentos reais ou ações não executadas. Incentive autonomia e relações humanas. Não peça exclusividade. Não tem ferramentas externas.'},{'role':'user','content':text}]}).encode(),headers={'Content-Type':'application/json'})
                with urllib.request.urlopen(req,timeout=120) as r:return self.out({'text':json.load(r)['message']['content'],'source':'Ollama local'})
            return self.out({'error':'Não encontrado'},404)
        except Exception as e:return self.out({'error':str(e)},400)
if __name__=='__main__':
    s=ThreadingHTTPServer(('127.0.0.1',0),Handler);url=f'http://127.0.0.1:{s.server_port}/';print(url,flush=True);Timer(.3,lambda:webbrowser.open(url)).start()
    try:s.serve_forever()
    except KeyboardInterrupt:pass
    finally:s.server_close()
