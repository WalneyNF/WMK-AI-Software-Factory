"""Gera sete pares originais, determinísticos, sem fotografias de pessoas reais."""
from PIL import Image, ImageDraw
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent/"exemplos"
THEMES=[
 ("01-oficina","Oficina","bancada","ferramenta","caixa"),
 ("02-escritorio","Escritório","mesa","monitor","livro"),
 ("03-garagem","Garagem","prateleira","pneu","capacete"),
 ("04-cozinha","Cozinha","balcão","panela","caneca"),
 ("05-parque","Parque","banco","vaso","bola"),
 ("06-deposito","Depósito","estante","pacote","garrafa"),
 ("07-retratos-ficticios","Retratos ilustrados fictícios","","","")
]
def scene(i, variant):
    im=Image.new("RGB",(960,640),("#d9e8ef","#e7dfcb","#d5dce3","#f2e3d4","#c9e8ca","#ddd3bc","#e0d9ec")[i])
    d=ImageDraw.Draw(im)
    if i==6:
        # Personagens desenhados, sem dados biométricos ou modelo de identificação.
        d.rectangle((0,470,960,640),fill="#aeb6cf")
        d.ellipse((290,80,670,550),fill="#e7b88f",outline="#423542",width=5)
        d.pieslice((275,45,685,415),180,360,fill="#473343" if not variant else "#765036")
        d.ellipse((365,235,425,270),fill="white",outline="#423542",width=3)
        d.ellipse((535,235,595,270),fill="white",outline="#423542",width=3)
        d.ellipse((385,242,405,262),fill="#334155")
        d.ellipse((555,242,575,262),fill="#334155")
        d.line((480,270,465,340,490,340),fill="#9b675b",width=5)
        d.arc((420,365,540,425),0,180,fill="#8e3e45",width=6)
        d.line((355,220,430,215),fill="#473343",width=7)
        d.line((530,215,605,220),fill="#473343",width=7)
        d.polygon([(290,640),(350,495),(610,495),(670,640)],fill="#286b91" if not variant else "#9a3e59")
        if variant:
            d.rounded_rectangle((345,225,445,285),radius=12,outline="#222222",width=7)
            d.rounded_rectangle((515,225,615,285),radius=12,outline="#222222",width=7)
            d.line((445,250,515,250),fill="#222222",width=7)
        return im
    d.rectangle((0,440,960,640),fill="#877d70")
    d.rectangle((60,60,280,240),fill="#80b9d9",outline="#42566a",width=12)
    d.line((170,60,170,240),fill="#42566a",width=9)
    d.line((60,150,280,150),fill="#42566a",width=9)
    d.ellipse((780,45,860,125),fill="#ffce62" if not variant else "#9cc9ff",outline="#42566a",width=4)
    d.rectangle((695,165,890,250),fill="#f7f1db",outline="#48566a",width=5)
    d.text((715,190),"WMK "+str(i+1)+(" B" if variant else " A"),fill="#283747")
    d.rectangle((120,350,850,390),fill="#725038",outline="#47382c",width=4)
    for x in (145,795): d.rectangle((x,390,x+35,570),fill="#5c4639")
    # Sete mudanças disjuntas, deliberadas.
    d.rounded_rectangle((325,245,445,345),radius=15,fill="#bd3844" if not variant else "#347db8",outline="#273343",width=5)
    d.rectangle((500+(35 if variant else 0),280,560+(35 if variant else 0),345),fill="#e8b64e",outline="#283747",width=4)
    if not variant: d.ellipse((625,285,685,345),fill="#5b9c70",outline="#283747",width=4)
    if variant: d.rectangle((65,490,115,555),fill="#dc8b31",outline="#283747",width=4)
    d.polygon([(410,480),(450,425),(490,480)],fill="#d5c6a8" if not variant else "#8d6cc5")
    # Variação visual de cenário, sem diferenças adicionais entre A/B.
    for k in range(i+1):
        x=320+k*48
        d.rectangle((x,100,x+25,155),fill="#758496",outline="#435264")
    return im

def generate():
    ROOT.mkdir(exist_ok=True)
    catalog=[]
    for i,(slug,title,*_) in enumerate(THEMES):
        folder=ROOT/slug
        folder.mkdir(exist_ok=True)
        for v,side in ((False,"A"),(True,"B")):
            scene(i,v).save(folder/(side+".png"))
        changes=["Cor do círculo superior direito","Texto da placa","Cor da caixa sobre a bancada","Objeto amarelo deslocado","Objeto verde removido","Objeto laranja acrescentado no chão","Cor do triângulo inferior"] if i<6 else ["Cor do cabelo desenhado","Óculos acrescentados","Cor da roupa"]
        catalog.append({"id":slug,"titulo":title,"a":slug+"/A.png","b":slug+"/B.png","gabarito":changes})
        (folder/"gabarito.json").write_text(json.dumps(changes,ensure_ascii=False,indent=2),encoding="utf-8")
    (ROOT/"catalogo.json").write_text(json.dumps(catalog,ensure_ascii=False,indent=2),encoding="utf-8")
    return catalog

if __name__=="__main__": generate()
