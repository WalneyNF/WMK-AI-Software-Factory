"""Algoritmos educacionais, sem bibliotecas externas."""
import math
def angle(a,b,c):
    u=[a[i]-b[i] for i in range(2)];v=[c[i]-b[i] for i in range(2)]
    d=math.hypot(*u)*math.hypot(*v)
    if d<1e-9:return None
    return math.degrees(math.acos(max(-1,min(1,sum(x*y for x,y in zip(u,v))/d))))
def pose(points,mode):
    if mode=="hand":
        if len(points)!=21:raise ValueError("Esperados 21 pontos")
        angles=[angle(points[i],points[i+1],points[i+2]) for i in (5,9,13,17)]
        straight=sum(a is not None and a>155 for a in angles)
        return {"angulos_dedos":angles,"dedos_estendidos_sem_polegar":straight,"regra":"indicador, medio, anelar e minimo; limiar 155 graus"}
    if len(points)!=13:raise ValueError("Esperados 13 pontos")
    return {"cotovelo_esquerdo":angle(points[2],points[3],points[4]),"cotovelo_direito":angle(points[5],points[6],points[7]),"joelho_esquerdo":angle(points[8],points[9],points[10]),"joelho_direito":angle(points[8],points[11],points[12])}
def inspect_pixels(width,height,rgb):
    # Segmentacao por cor em cena controlada. Nao recebe o gabarito.
    if not (1<=width<=640 and 1<=height<=480 and len(rgb)==width*height*3):raise ValueError("Imagem invalida")
    labels=bytearray(width*height)
    for i in range(width*height):
        r,g,b=rgb[3*i:3*i+3]
        if r>170 and g<100 and b<100:labels[i]=1
        elif g>150 and r<100 and b<140:labels[i]=2
    found=[]
    for i in range(len(labels)):
        label=labels[i]
        if not label:continue
        labels[i]=0;stack=[i];x0=x1=i%width;y0=y1=i//width;area=0
        while stack:
            j=stack.pop();x=j%width;y=j//width;area+=1
            x0=min(x0,x);x1=max(x1,x);y0=min(y0,y);y1=max(y1,y)
            for k,valid in ((j-1,x>0),(j+1,x+1<width),(j-width,y>0),(j+width,y+1<height)):
                if valid and labels[k]==label:labels[k]=0;stack.append(k)
        if area>=20:found.append({"classe":"rejeitado" if label==1 else "aprovado","bbox":[x0,y0,x1-x0+1,y1-y0+1],"area_px":area})
    return found
def production(total,rejected,seconds):
    if total<0 or rejected<0 or rejected>total or seconds<0:raise ValueError("Indicadores invalidos")
    return {"total":total,"aprovados":total-rejected,"rejeitados":rejected,"qualidade_pct":100*(total-rejected)/total if total else None,"pecas_por_min":60*total/seconds if seconds else None}
