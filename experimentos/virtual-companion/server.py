import json, urllib.request, webbrowser, datetime, unicodedata
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Timer
ROOT=Path(__file__).resolve().parent
def reply(text,profile):
    q=''.join(c for c in unicodedata.normalize('NFD',text.lower()) if not unicodedata.combining(c)).strip(' ?!.')
    if q in ('que horas sao','hora','qual a hora'):return 'Agora são '+datetime.datetime.now().strftime('%H:%M')+'.'
    if q in ('qual a data','que dia e hoje','data'):return 'Hoje é '+datetime.date.today().strftime('%d/%m/%Y')+'.'
    if q in ('quais meus gostos','quais sao meus gostos'):return 'Preferências cadastradas: '+(profile.get('likes') or 'nenhuma ainda')+'.'
    if q in ('oi','ola','bom dia','boa tarde','boa noite'):return 'Olá! Sou '+profile.get('name','Genesis')+'. Podemos conversar ou experimentar uma tarefa.'
    return None
class Handler(BaseHTTPRequestHandler):
    def valid(self):
        h='127.0.0.1:'+str(self.server.server_port)
        return self.headers.get('Host')==h and self.headers.get('Origin') in (None,'http://'+h)
    def send(self,obj,status=200):
        b=json.dumps(obj,ensure_ascii=False).encode()
        self.send_response(status);self.send_header('Content-Type','application/json; charset=utf-8');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
    def do_GET(self):
        if not self.valid():return self.send({'error':'Origem inválida'},403)
        if self.path=='/':
            b=(ROOT/'index.html').read_bytes();self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
        elif self.path=='/models':
            try:
                with urllib.request.urlopen('http://127.0.0.1:11434/api/tags',timeout=5) as r:self.send({'models':[m['name'] for m in json.load(r)['models']]})
            except Exception:self.send({'models':[]})
        else:self.send({'error':'Não encontrado'},404)
    def do_POST(self):
        if not self.valid() or self.path!='/talk':return self.send({'error':'Não permitido'},403)
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 0<size<65536:raise ValueError('Tamanho inválido')
            j=json.loads(self.rfile.read(size));text=str(j['text'])[:2000];p={k:str(j.get('profile',{}).get(k,''))[:500] for k in ('name','likes','style')}
            answer=reply(text,p)
            if answer is not None:return self.send({'text':answer,'source':'Regra Python'})
            if not j.get('model'):return self.send({'text':'O modo básico entende saudações, hora, data e preferências. Selecione um modelo Ollama para conversa livre.','source':'Modo básico'})
            messages=[{'role':'system','content':'Você é um personagem virtual de software chamado '+p['name']+'. Converse em português, de forma breve, estilo '+p['style']+'. Preferências informadas: '+p['likes']+'. Não alegue consciência, sentimentos reais, acesso a arquivos ou execução de tarefas que não realizou. Não solicite exclusividade emocional. Encoraje autonomia e relações humanas.'}]
            for m in j.get('history',[])[-8:]:
                if m.get('role') in ('user','assistant'):messages.append({'role':m['role'],'content':str(m.get('content',''))[:2000]})
            messages.append({'role':'user','content':text})
            req=urllib.request.Request('http://127.0.0.1:11434/api/chat',data=json.dumps({'model':str(j['model'])[:120],'messages':messages,'stream':False,'options':{'num_predict':160}}).encode(),headers={'Content-Type':'application/json'})
            with urllib.request.urlopen(req,timeout=120) as r:answer=json.load(r)['message']['content']
            self.send({'text':answer,'source':'Ollama local'})
        except Exception as e:self.send({'error':str(e)},400)
if __name__=='__main__':
    s=ThreadingHTTPServer(('127.0.0.1',0),Handler);url=f'http://127.0.0.1:{s.server_port}/';print(url,flush=True);Timer(.3,lambda:webbrowser.open(url)).start()
    try:s.serve_forever()
    except KeyboardInterrupt:pass
    finally:s.server_close()
