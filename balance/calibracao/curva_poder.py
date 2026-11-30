# Etapa 6: nota de poder do jogador (escala do inimigo de referência com 50% de vitória), por luta da run e por árvore.
import json,glob,os,collections,math,sys
import numpy as np
D='balance/out/endgame/e15_ref/'
data=collections.defaultdict(list)   # (nós, índice da luta 1..27) -> [(ln escala, venceu)]
for fn in glob.glob(D+'*.jsonl'):
  n=int(os.path.basename(fn).split('_')[0][1:])
  for l in open(fn):
    r=json.loads(l);k=0
    for f in r['fights']:
      if f.get('event'):continue
      k+=1
      for sc,w in f.get('duel') or []:data[(n,k)].append((math.log(sc),w))
def fit(pts):
  x=np.array([p[0] for p in pts]);y=np.array([p[1] for p in pts]);a,b=0.0,-3.0
  for _ in range(60):
    z=a+b*x;p=1/(1+np.exp(-z));W=p*(1-p)+1e-9
    g=np.array([np.sum(y-p),np.sum((y-p)*x)]);H=np.array([[np.sum(W),np.sum(W*x)],[np.sum(W*x),np.sum(W*x*x)]])
    try:d=np.linalg.solve(H,g)
    except Exception:break
    a+=d[0];b+=d[1]
    if np.abs(d).max()<1e-7:break
  return math.exp(-a/b) if b<0 else float('nan')
trees=sorted({n for n,_ in data});P={}
for n in trees:
  for k in range(1,28):
    if data.get((n,k)):P[(n,k)]=fit(data[(n,k)])
json.dump({f'{n}_{k}':v for (n,k),v in P.items()},open('balance/calibracao/curva_poder.json','w'))
# fator do inimigo hoje por luta (mapa × etapa; tipo simples, sem barreira)
MAP=[1,1.16,1.235]
print('| Luta | Camada | '+' | '.join(f'{n} nós' for n in trees)+' | Inimigo simples hoje |');print('|---|---|'+'---|'*(len(trees)+1))
FL=[1,3,5,6,8,10,11,13,15]
for k in range(1,28):
  m=(k-1)//9;i=(k-1)%9;st=0.8+min(8,i)*0.02;ent=(1,1.118,1.24)[m] if i<2 else 1
  print(f'| {k} | {FL[i]+15*m} | '+' | '.join(f"{P.get((n,k),float('nan')):.2f}" for n in trees)+f' | {MAP[m]*st*ent:.2f} |')
