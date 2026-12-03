import sqlite3, unicodedata, re, random
def norm(s):
    return ' '.join(''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)).split())
class Brain:
    def __init__(self,path):
        self.path=path
        with self.connect() as c:
            c.execute('CREATE TABLE IF NOT EXISTS knowledge (key TEXT PRIMARY KEY, label TEXT NOT NULL, value TEXT NOT NULL)')
            cols={r[1] for r in c.execute('PRAGMA table_info(knowledge)')}
            for col in ('source','retrieved'):
                if col not in cols:c.execute('ALTER TABLE knowledge ADD COLUMN '+col+" TEXT NOT NULL DEFAULT ''")
    def connect(self):return sqlite3.connect(self.path)
    def teach(self,key,value,source='',retrieved=''):
        key,value=key.strip(),value.strip()
        if not key or not value or len(key)>120 or len(value)>1000:raise ValueError('Informe assunto e descrição válidos.')
        with self.connect() as c:c.execute('INSERT INTO knowledge (key,label,value,source,retrieved) VALUES (?,?,?,?,?) ON CONFLICT(key) DO UPDATE SET label=excluded.label,value=excluded.value,source=excluded.source,retrieved=excluded.retrieved',(norm(key),key,value,source,retrieved))
    def forget(self,key):
        with self.connect() as c:c.execute('DELETE FROM knowledge WHERE key=?',(norm(key),))
    def all(self):
        with self.connect() as c:return [{'key':k,'value':v,'source':s,'retrieved':t} for k,v,s,t in c.execute('SELECT label,value,source,retrieved FROM knowledge ORDER BY key')]
    def lookup(self,text):
        q=norm(text).strip(' ?!.')
        if q in ('oi','ola','bom dia','boa tarde','boa noite'):return {'text':'Olá! Podemos explorar o laboratório, estudar ou conversar.','source':'Regra local'}
        for prefix in ('o que e ','quem e ','me fale sobre ','o que voce sabe sobre '):
            if q.startswith(prefix):
                q=q[len(prefix):]
                q=re.sub(r'^(uma|um|a|o|as|os) ', '', q)
                break
        with self.connect() as c:r=c.execute('SELECT value,source,retrieved FROM knowledge WHERE key=?',(q,)).fetchone()
        return {'text':r[0],'source':r[1] or 'Memória local','retrieved':r[2]} if r else None
    def ask(self,text):
        r=self.lookup(text)
        return r['text'] if r else None
# Q-learning em grade 5x5; apenas ambiente virtual.
WALLS={(1,1),(1,2),(3,2),(3,3)}
GOAL=(4,4)
MOVES=((1,0),(0,1),(-1,0),(0,-1))
def step(s,a):
    dx,dy=MOVES[a];t=(s[0]+dx,s[1]+dy)
    if not (0<=t[0]<5 and 0<=t[1]<5) or t in WALLS:return s,-2
    return t,20 if t==GOAL else -1
def train(episodes=200,seed=7):
    episodes=max(1,min(2000,int(episodes)));rng=random.Random(seed);q={};wins=0
    for _ in range(episodes):
        s=(0,0)
        for i in range(80):
            v=q.setdefault(s,[0.]*4);a=rng.randrange(4) if rng.random()<.25 else max(range(4),key=lambda a:v[a])
            t,r=step(s,a);future=0 if t==GOAL else max(q.setdefault(t,[0.]*4))
            v[a]+=.2*(r+.9*future-v[a]);s=t
            if s==GOAL:wins+=1;break
    s=(0,0);path=[s]
    for _ in range(30):
        if s==GOAL:break
        v=q.get(s,[0.]*4);s,_=step(s,max(range(4),key=lambda a:v[a]));path.append(s)
    return {'episodes':episodes,'wins':wins,'path':path,'success':s==GOAL,'walls':sorted(WALLS),'goal':GOAL}
