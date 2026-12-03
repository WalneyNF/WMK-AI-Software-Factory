"""Pequenos datasets tabulares e regressão linear, somente biblioteca padrão."""
import csv,io,math,statistics,random,hashlib
CATALOG=[
 {'name':'UCI Machine Learning','url':'https://archive.ics.uci.edu/','topic':'Classificação e indústria'},
 {'name':'Brasileirão 2003–2024','url':'https://github.com/adaoduque/Brasileirao_Dataset','topic':'Futebol'},
 {'name':'Banco Mundial','url':'https://data.worldbank.org/','topic':'Economia'},
 {'name':'IBGE','url':'https://www.ibge.gov.br/','topic':'Brasil'},
 {'name':'Dados.gov.br','url':'https://dados.gov.br/','topic':'Dados governamentais'}]
DEMO='horas,pecas\n'+'\n'.join(f'{i},{12*i+3+(i%3-1)*2}' for i in range(1,31))
def parse(text):
    if not isinstance(text,str) or len(text.encode())>2_000_000:raise ValueError('CSV limitado a 2 MB')
    text=text.lstrip('\ufeff')
    try:dialect=csv.Sniffer().sniff(text[:8192],delimiters=',;\t')
    except csv.Error:dialect=csv.excel
    reader=csv.reader(io.StringIO(text),dialect)
    headers=next(reader,[])
    headers=[h.strip() for h in headers]
    if not headers or len(headers)>100 or len(set(headers))!=len(headers) or any(not h for h in headers):raise ValueError('Cabeçalho inválido ou duplicado')
    rows=[]
    for row in reader:
        if not row:continue
        if len(row)!=len(headers):raise ValueError('Linha com número incorreto de colunas')
        rows.append(row)
        if len(rows)>20000:raise ValueError('Limite de 20 mil linhas')
    if not rows:raise ValueError('CSV sem dados')
    return headers,rows
def number(s):
    try:
        x=float(s.strip().replace(',','.'))
        return x if math.isfinite(x) and abs(x)<=1e100 else None
    except ValueError:return None
def inspect(text):
    h,r=parse(text);stats=[]
    for i,name in enumerate(h):
        vals=[number(row[i]) for row in r];v=[x for x in vals if x is not None]
        stats.append({'column':name,'numeric':len(v),'missing':sum(not row[i].strip() for row in r),'mean':statistics.mean(v) if v else None,'min':min(v) if v else None,'max':max(v) if v else None})
    return {'rows':len(r),'columns':h,'stats':stats,'preview':r[:8],'sha256':hashlib.sha256(text.encode()).hexdigest()}
def fit(text,x,y):
    h,r=parse(text)
    if x==y or x not in h or y not in h:raise ValueError('Selecione duas colunas distintas')
    pairs=[(number(row[h.index(x)]),number(row[h.index(y)])) for row in r]
    pairs=[(a,b) for a,b in pairs if a is not None and b is not None]
    if len(pairs)<10:raise ValueError('Necessárias ao menos 10 linhas numéricas completas')
    random.Random(42).shuffle(pairs);n=max(2,len(pairs)//5);test=pairs[:n];train=pairs[n:]
    mx=statistics.mean(a for a,b in train);my=statistics.mean(b for a,b in train)
    den=sum((a-mx)**2 for a,b in train)
    if den==0:raise ValueError('Variável X constante no treino')
    slope=sum((a-mx)*(b-my) for a,b in train)/den;intercept=my-slope*mx
    err=[abs(b-(slope*a+intercept)) for a,b in test]
    baseline=statistics.mean(abs(b-my) for a,b in test)
    return {'x':x,'y':y,'slope':slope,'intercept':intercept,'train':len(train),'test':len(test),'excluded':len(r)-len(pairs),'mae':statistics.mean(err),'baseline_mae':baseline,'points':[[a,b,slope*a+intercept] for a,b in test[:100]],'sha256':hashlib.sha256(text.encode()).hexdigest()}
