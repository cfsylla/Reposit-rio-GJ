# Etapa 6/6b: monta as tabelas do modelo de poder.
#  - F50[tipo][luta]: escala (fator atual × escala do duelo) em que o jogador com 20 nós empata com o inimigo real (e16, R20).
#  - ganho da árvore: poder com N nós ÷ poder com 20 nós, média das lutas (e15, inimigo de referência).
import json,glob,os,math,collections
import numpy as np
def fit(pts):
  x=np.array([p[0] for p in pts]);y=np.array([p[1] for p in pts]);a,b=0.0,-3.0
  for _ in range(80):
    p=1/(1+np.exp(-(a+b*x)));W=p*(1-p)+1e-9;g=np.array([np.sum(y-p),np.sum((y-p)*x)])
    H=np.array([[np.sum(W),np.sum(W*x)],[np.sum(W*x),np.sum(W*x*x)]])
    try:d=np.linalg.solve(H,g)
    except Exception:break
    a+=d[0];b+=d[1]
    if np.abs(d).max()<1e-8:break
  return -a/b if b<0 else float('nan')
O='balance/out/endgame/'
# F50 a partir do duelo real
real=collections.defaultdict(list);cnt=collections.Counter()
for fn in glob.glob(O+'e16_ref/R20_*.jsonl'):
  for l in open(fn):
    r=json.loads(l)
    for f in r['fights']:
      x=f.get('real')
      if not x:continue
      k=(f['act']-1)*9+min(9,max(1,x['ls']))
      for sc,w in x['duel']:real[(x['type'],k)].append((math.log(sc*x['cur']),w))
      cnt[(x['type'],k)]+=1
F={}
for t in ['simples','elite','ordem','boss']:
  ks=sorted(k for (tt,k) in real if tt==t and cnt[(tt,k)]>=8)
  F[t]={'k':ks,'v':[round(math.exp(fit(real[(t,k)])),4) for k in ks],'n':[cnt[(t,k)] for k in ks]}
# ganho da árvore pelo duelo de referência
ref=collections.defaultdict(list)
for fn in glob.glob(O+'e15_ref/*.jsonl'):
  n=int(os.path.basename(fn).split('_')[0][1:])
  for l in open(fn):
    k=0
    for f in json.loads(l)['fights']:
      if f.get('event'):continue
      k+=1
      for sc,w in f.get('duel') or []:ref[(n,k)].append((math.log(sc),w))
trees=sorted({n for n,_ in ref});P={key:fit(v) for key,v in ref.items() if len(v)>=20}
gain=[]
for n in trees:
  d=sorted(P[(n,k)]-P[(20,k)] for k in range(1,28) if (n,k) in P and (20,k) in P and not math.isnan(P[(n,k)]) and not math.isnan(P[(20,k)]))
  gain.append(round(math.exp(float(np.median(d))),4))  # mediana: robusta às células ruidosas das árvores grandes
curve={n:[round(math.exp(P[(n,k)]),3) if (n,k) in P else None for k in range(1,28)] for n in trees}
json.dump({'f50':F,'tree':{'nodes':trees,'gain':gain},'curve':curve},open('balance/calibracao/modelo_dados.json','w'),indent=1)
print('árvore',dict(zip(trees,gain)))
for t,row in F.items():print(t,list(zip(row['k'],row['v'],row['n'])))
print('curva 20 nós',curve.get(20))
# "Hoje" escrito no modelo: razão fator atual ÷ F50 por célula, ajustada por k·g^(degrau+progresso)·W (α = 0).
RK={'simples':0,'elite':1,'ordem':2,'boss':3};X=[];Y=[];rows=[]
curs=collections.defaultdict(list)
for fn in glob.glob(O+'e16_ref/R20_*.jsonl'):
  for l in open(fn):
    for f in json.loads(l)['fights']:
      x=f.get('real')
      if x:curs[(x['type'],(f['act']-1)*9+min(9,max(1,x['ls'])))].append(x['cur'])
for t,row in F.items():
  for k,v in zip(row['k'],row['v']):
    c=sum(curs[(t,k)])/len(curs[(t,k)]);r=c/v;rows.append((t,k,round(c,3),v,round(r,3)))
    X.append([1,RK[t]+(k-1)/9,1 if t=='boss' else 0]);Y.append(math.log(r))
b=np.linalg.lstsq(np.array(X),np.array(Y),rcond=None)[0]
hoje={'k':round(math.exp(b[0]),3),'g':round(math.exp(b[1]),3),'W':round(math.exp(b[2]),3)}
print('hoje no modelo',hoje)
print('célula (tipo, luta, fator hoje, F50, razão)');[print(r) for r in rows]
d=json.load(open('balance/calibracao/modelo_dados.json'));d['hoje']=hoje;d['celulas_hoje']=rows;json.dump(d,open('balance/calibracao/modelo_dados.json','w'),indent=1)
