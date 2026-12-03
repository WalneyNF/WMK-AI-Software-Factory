"""Pesquisa restrita à API pública MediaWiki, sem execução de conteúdo remoto."""
import json, urllib.request, urllib.parse, datetime
LANGS={'pt','en'}
def search(query,lang='pt'):
    query=query.strip()
    if not query or len(query)>200 or lang not in LANGS:raise ValueError('Consulta ou idioma inválido.')
    params={'action':'query','generator':'search','gsrsearch':query,'gsrlimit':5,'prop':'extracts|info','exintro':1,'explaintext':1,'exchars':900,'inprop':'url','format':'json','formatversion':2}
    url='https://'+lang+'.wikipedia.org/w/api.php?'+urllib.parse.urlencode(params)
    req=urllib.request.Request(url,headers={'User-Agent':'WMK-NEO-Research/0.2 (https://github.com/WalneyNF/WMK-AI-Software-Factory)'})
    with urllib.request.urlopen(req,timeout=15) as r:
        data=json.loads(r.read(1000000))
    if 'error' in data:raise ValueError('Erro da API Wikipedia: '+str(data['error'].get('info',''))[:300])
    result=[]
    for p in sorted(data.get('query',{}).get('pages',[]),key=lambda p:p.get('index',999)):
        extract=p.get('extract','').strip()
        if extract:
            result.append({'title':p['title'][:120],'extract':extract[:900],'url':'https://'+lang+'.wikipedia.org/?curid='+str(int(p['pageid'])),'retrieved':datetime.datetime.now(datetime.timezone.utc).isoformat(),'provider':'Wikipedia','license_url':'https://creativecommons.org/licenses/by-sa/4.0/'})
    return result
def source_url(url):
    u=urllib.parse.urlparse(url)
    return u.scheme=='https' and u.netloc in ('pt.wikipedia.org','en.wikipedia.org') and u.path=='/' and bool(__import__('re').fullmatch(r'curid=[0-9]+',u.query)) and not u.fragment
