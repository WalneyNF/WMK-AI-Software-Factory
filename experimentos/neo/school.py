"""Escola local: lições originais, recuperação lexical e práticas verificáveis."""
import json,re,math,sqlite3,datetime
from brain import norm
LESSONS=[
("python","Python","Python é uma linguagem de programação. Funções são definidas com def e retornam valores com return. Listas podem ser percorridas com for.","https://docs.python.org/pt-br/3/tutorial/",["linguagem de programação","função def return","lista e repetição"],["Como definir uma função?","Como percorrer uma lista?"]),
("sqlite","SQLite","SQLite é um banco de dados embutido. Em Python, sqlite3.connect abre uma conexão. Use parâmetros ? nas consultas para separar dados de SQL.","https://docs.python.org/pt-br/3/library/sqlite3.html",["banco de dados","consulta sql","persistência memória"],["Como guardar dados persistentes?","Como consultar um banco?"]),
("vosk","Vosk","Vosk reconhece fala offline. KaldiRecognizer recebe blocos PCM e fornece resultados parciais e finais em JSON. Um modelo acústico adequado ao idioma é necessário.","https://github.com/WalneyNF/vosk-api",["reconhecimento de fala","áudio para texto","transcrever wav"],["Como transcrever uma gravação?","Como reconhecer fala offline?"]),
("piper","Piper","Piper sintetiza fala a partir de texto com modelos de voz ONNX. A saída pode ser WAV. Verifique as licenças do motor e de cada voz.","https://github.com/WalneyNF/piper1-gpl",["síntese de voz","texto para áudio","gerar fala wav"],["Como produzir voz artificial?","Como falar um texto?"]),
("whisper","Whisper","Whisper é um modelo de reconhecimento de fala. whisper.cpp permite inferência local em CPU e modelos quantizados; use modelos multilíngues para português.","https://github.com/WalneyNF/whisper.cpp",["whisper transcrição","modelo multilíngue","áudio reconhecimento alternativo"],["Qual alternativa multilíngue ao Vosk?"]),
("wake","openWakeWord","openWakeWord detecta palavras de ativação em áudio. Não transcreve frases. Um nome personalizado em português exige um modelo adequado e avaliação de falsos disparos.","https://github.com/WalneyNF/openWakeWord",["palavra de ativação","detectar nome","acordar assistente"],["Como detectar palavra de ativação?"]),
("vision","Visão computacional","Imagens digitais são matrizes de pixels. Segmentação por cor separa regiões com critérios numéricos; iluminação e ruído podem causar erros.","https://docs.opencv.org/",["imagem pixels","segmentação cor","câmera visão"],["Como segmentar uma imagem?"]),
("blueprints","Blueprints","Um grafo visual conecta nodes com entradas e saídas. Um executor verifica tipos e dependências e executa operações registradas, evitando código arbitrário.","https://github.com/WalneyNF/WMK-AI-Software-Factory",["programação visual","nodes conexões","grafo executar"],["Como conectar nodes?"]),
("rag","RAG","RAG recupera documentos relevantes e fornece trechos ao modelo de linguagem. Não modifica os pesos do modelo. Fontes e data devem ser preservadas.","https://github.com/WalneyNF/E.V.A.",["recuperação documentos","memória semântica","contexto modelo"],["Como consultar conhecimentos sem treinar pesos?"]),
("ml","Regressão","Regressão linear estima y = ax + b. Ajuste coeficientes no treino e avalie em dados separados. MAE mede a média dos erros absolutos.","https://github.com/WalneyNF/WMK-AI-Software-Factory",["regressão linear","previsão numérica","erro absoluto médio"],["Como estimar produção numérica?"]),
("rl","Q-learning","Q-learning atualiza valores de ações com recompensas e estimativas futuras. Em um estado terminal, o valor futuro é zero. Exploração permite descobrir alternativas.","https://github.com/WalneyNF/WMK-AI-Software-Factory",["recompensa exploração","aprendizado reforço","navegar grade"],["Como aprender por recompensas?"]),
("ollama","Ollama","Ollama disponibiliza modelos locais para inferência. Alterar um prompt ou criar um alias não modifica pesos. A API local pode receber mensagens de conversação.","https://github.com/ollama/ollama",["modelo local","inferência linguagem","provedor ollama"],["Como usar modelo de linguagem local?"])
]
def tokens(text):return set(re.findall(r'[a-z0-9]+',norm(text)))-{'como','de','a','o','e','um','uma','para','em','qual','que','os','as'}
class School:
    def __init__(self,brain,path):
        self.brain=brain;self.path=path
        with sqlite3.connect(path) as c:c.execute('CREATE TABLE IF NOT EXISTS school_progress (id TEXT PRIMARY KEY, studied TEXT)')
    def status(self):
        with sqlite3.connect(self.path) as c:done=dict(c.execute('SELECT id,studied FROM school_progress'))
        return [{'id':i,'title':t,'text':v,'source':s,'studied':done.get(i)} for i,t,v,s,examples,questions in LESSONS]
    def study(self,ids):
        ids=set(ids)
        if not ids or not ids.issubset({x[0] for x in LESSONS}):raise ValueError('Selecione lições válidas')
        for i,t,v,s,examples,questions in LESSONS:
            if i not in ids:continue
            # Prefixo separado preserva conhecimentos manuais existentes.
            self.brain.teach('Lição EVA: '+t,v,s,datetime.datetime.now(datetime.timezone.utc).isoformat())
            with sqlite3.connect(self.path) as c:c.execute('INSERT OR REPLACE INTO school_progress VALUES (?,?)',(i,datetime.datetime.now(datetime.timezone.utc).isoformat()))
        return self.status()
    def classify(self,question):
        done={x['id'] for x in self.status() if x['studied']}
        q=tokens(question)
        scores=[]
        for i,t,v,s,examples,questions in LESSONS:
            if i not in done:continue
            terms=tokens(t+' '+ ' '.join(examples))
            score=len(q&terms)/math.sqrt(max(1,len(q)*len(terms)))
            if score>0:scores.append((score,i,t,v,s))
        scores.sort(reverse=True)
        if not scores or scores[0][0]<.16 or (len(scores)>1 and scores[0][0]-scores[1][0]<.04):return None
        score,i,t,v,s=scores[0]
        return {'text':v,'source':s,'lesson':i,'score':score}
    def exam(self):
        # Questões distintas dos exemplos usados no índice.
        results=[]
        for i,t,v,s,examples,questions in LESSONS:
            for q in questions:
                r=self.classify(q);results.append({'question':q,'expected':i,'actual':r['lesson'] if r else None,'ok':bool(r and r['lesson']==i)})
        return {'correct':sum(x['ok'] for x in results),'total':len(results),'results':results}
def practice():
    import tempfile
    from pathlib import Path
    from datasets import fit,DEMO
    from brain import train
    out=[]
    for name,fn in [('Python: média',lambda:sum([10,20,30])/3==20),('SQLite: consulta parametrizada',lambda:sqlite_check()),('Regressão: dados sintéticos',lambda:fit(DEMO,'horas','pecas')['mae']<4),('Q-learning: alcançar meta',lambda:train(200)['success'])]:
        try:out.append({'name':name,'ok':bool(fn())})
        except Exception as e:out.append({'name':name,'ok':False,'error':str(e)})
    return out
def sqlite_check():
    with sqlite3.connect(':memory:') as c:
        c.execute('CREATE TABLE t (v INTEGER)');c.execute('INSERT INTO t VALUES (?)',(42,));return c.execute('SELECT v FROM t WHERE v=?',(42,)).fetchone()==(42,)
