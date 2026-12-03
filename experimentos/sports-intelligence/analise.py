"""Auditoria e analise historica de classificacoes por temporada. Python 3.11+."""
import csv
import json
import math
import argparse
from pathlib import Path
from collections import Counter, defaultdict

FIELDS=("season","place","team","points","played","won","draw","loss","goals","goals_taken","goals_diff")
def load(path):
    with open(path,encoding="utf-8-sig",newline="") as f:
        reader=csv.DictReader(f)
        if not reader.fieldnames or not set(FIELDS).issubset(reader.fieldnames):
            raise ValueError("CSV sem as colunas obrigatorias.")
        rows=[]
        for line,row in enumerate(reader,2):
            try:
                item={k:(row[k].strip() if k=="team" else int(row[k])) for k in FIELDS}
                if not item["team"] or item["played"]<=0: raise ValueError("clube vazio ou jogos invalidos")
                rows.append(item)
            except (ValueError,TypeError,AttributeError) as e:
                raise ValueError(f"Linha {line}: {e}") from e
    if not rows: raise ValueError("CSV vazio.")
    return rows

def audit(rows):
    seen=Counter((r["season"],r["team"]) for r in rows)
    flags=[]
    for r in rows:
        reasons=[]
        if r["played"]!=r["won"]+r["draw"]+r["loss"]: reasons.append("partidas")
        if r["goals_diff"]!=r["goals"]-r["goals_taken"]: reasons.append("saldo")
        if r["points"]!=3*r["won"]+r["draw"]: reasons.append("pontos")
        if seen[(r["season"],r["team"])]>1: reasons.append("duplicidade")
        if reasons: flags.append({"season":r["season"],"team":r["team"],"flags":reasons,"points_reported":r["points"],"points_formula":3*r["won"]+r["draw"]})
    return flags

def analyze(rows):
    winners=[r for r in rows if r["place"]==1]
    groups=defaultdict(list)
    for r in rows: groups[r["team"]].append(r)
    teams=[]
    for team,rs in groups.items():
        games=sum(r["played"] for r in rs)
        teams.append({"team":team,"seasons":len(rs),"games":games,"points_per_game":sum(r["points"] for r in rs)/games,"goals_per_game":sum(r["goals"] for r in rs)/games,"goals_taken_per_game":sum(r["goals_taken"] for r in rs)/games})
    return {"rows":len(rows),"seasons":sorted({r["season"] for r in rows}),"teams":len(groups),"champions":sorted(winners,key=lambda r:r["season"]),"titles":dict(Counter(r["team"] for r in winners).most_common()),"team_stats":sorted(teams,key=lambda r:-r["points_per_game"]),"audit":audit(rows)}

def poisson(lam,n=30):
    if not math.isfinite(lam) or not 0<=lam<=10: raise ValueError("lambda fora de 0..10")
    p=[math.exp(-lam)]
    for k in range(1,n+1): p.append(p[-1]*lam/k)
    return p

def prediction(a,b,minute=0,ga=0,gb=0):
    if not 0<=minute<=90 or min(ga,gb)<0: raise ValueError("tempo/placar invalido")
    if not all(math.isfinite(x) and 0<=x<=10 for x in (a,b)): raise ValueError("taxa invalida")
    pa,pb=poisson(a*(90-minute)/90),poisson(b*(90-minute)/90)
    w=d=l=0.
    for i,p in enumerate(pa):
        for j,q in enumerate(pb):
            if ga+i>gb+j:w+=p*q
            elif ga+i==gb+j:d+=p*q
            else:l+=p*q
    z=w+d+l
    return {"win_a":w/z,"draw":d/z,"win_b":l/z,"note":"Poisson independente, taxas fornecidas, nao treinado no CSV"}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("csv",type=Path)
    p.add_argument("--saida",type=Path,default=Path("relatorio.json"))
    a=p.parse_args()
    result=analyze(load(a.csv))
    a.saida.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
    print(f'{result["rows"]} registros, {len(result["seasons"])} temporadas, {result["teams"]} clubes, {len(result["audit"])} registros sinalizados.')
    print("Relatorio:",a.saida.resolve())
if __name__=="__main__":main()
