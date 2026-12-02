# Rodada 6 (02/12, pedido do Carlos): mapa 3 mais difícil e mesma escada do jogo base no endgame:
#   mapa 1 < mapa 2 < mapa 3 e boss 1 < boss 2 < boss 3 (também elites e lutas apertadas).
# Mesma alavanca da rodada 5 (mapBoost só no endgame + escala por desafio); reaproveita as 30 avaliações da rodada 5.
# Escada medida em prontos + jogador: chance de perder cada luta no mapa (L), cada boss (B), cada elite (El), lutas apertadas (T).
import json,os,sys,collections,time,importlib.util
R='/home/user/Reposit-rio-GJ';os.chdir(R)
a_=sys.argv;sys.argv=[a_[0]]
sp=importlib.util.spec_from_file_location('o5','balance/calibracao/otimizar5.py');o5=importlib.util.module_from_spec(sp);sp.loader.exec_module(o5)
sys.argv=a_
o5.OUT='balance/out/otim6';os.makedirs(o5.OUT,exist_ok=True)
LEVELS,PRE,PID,load=o5.LEVELS,o5.PRE,o5.PID,o5.load
gap,band=o5.gap,o5.band
NP=4;LO=[0.9,0.9,0.8,0.0];HI=[1.8,1.8,1.4,0.03]
BANDS={'a':(1,4),'b':(7,10),'c':(13,16)}
def ladder(d):
  m={};c=collections.defaultdict(lambda:[0,0])
  for lv in LEVELS:
    bd=[b for b,v in BANDS.items() if lv in v][0]
    for dk in PRE+PID:
      for r in load(f'{d}/E{lv:02d}_{dk}.jsonl'):
        for x in r['fights']:
          if x.get('event'):continue
          a=x['act'];lost=x['result']!='win'
          tight=any(q['r']!='win' for q in x['rounds'])
          for k in('L',{'boss':'B','elite':'El'}.get(x['type'])):
            if k:c[(k,a)][0]+=1;c[(k,a)][1]+=lost;c[(k+bd,a)][0]+=1;c[(k+bd,a)][1]+=lost
          c[('T'+bd,a)][0]+=1;c[('T'+bd,a)][1]+=tight
  for (k,a),(n,l) in c.items():m[f'{k}{a}']=100*l/max(1,n)
  return m
def metrics(d):m=o5.metrics(d);m.update(ladder(d));return m
def score(m):
  T=collections.OrderedDict()
  # (03/12, Carlos) na dúvida, o jogo mais difícil é preferível ao mais fácil: passar do alvo para o lado fácil custa ~2× mais que para o difícil
  T['prontos']=gap(10,m['Ep'],2.2)+sum(gap(5,m[f'Ep{lv}'],2.2) for lv in LEVELS)+gap(m['Ep'],30,1.5)
  T['jogador']=gap(35,m['Ejog'],4)+gap(m['Ejog'],60,2.5);T['meta']=gap(70,m['Emeta_max'],4)+gap(m['Emeta_max'],80,2.2)
  T['mapa1']=gap(m['T1'],35,3)+gap(25,m['T1'],2)
  # escada: cada mapa mais difícil que o anterior, com folga mínima
  for k,mg,s in(('T',2,2),('L',0.2,0.3),('B',2,1.5),('El',0.2,0.5)):
    T['escada_'+k]=gap(m[k+'1']+mg,m[k+'2'],s)+gap(m[k+'2']+mg,m[k+'3'],s)
  # (03/12, Carlos) a escada vale dentro de cada faixa de nível (1–4, 7–10, 13–16), não só na média de todos os níveis
  for b in BANDS:
    for k,mg,s in(('T',2,3),('L',0.2,0.5),('B',2,3)):
      T['escada_'+k+b]=gap(m[k+b+'1']+mg,m[k+b+'2'],s)+gap(m[k+b+'2']+mg,m[k+b+'3'],s)
  # sem salto brusco no mapa 3
  T['salto3']=gap(m['T3'],m['T2']+10,2)+gap(m['L3'],2*m['L2'],0.3)
  T['mortes']=gap(15,m['D1'],3)+gap(20,m['D3'],3)
  return sum(T.values()),T
LOG='balance/calibracao/otim6_log.jsonl';cache={}
def tdir(t):return 'balance/out/'+t if t.startswith('otim5/') else f'balance/out/otim6/{t}'
if os.path.exists(LOG):
  for l in open(LOG):r=json.loads(l);r['m']=metrics(tdir(r['tag']));cache[tuple(r['x'])]=r
else:
  for l in open('balance/calibracao/otim5_log.jsonl'):
    r=json.loads(l);r['m']=metrics(f'balance/out/otim5/{r["tag"]}');r['tag']='otim5/'+r['tag'];cache[tuple(r['x'])]=r
    open(LOG,'a').write(json.dumps({k:v for k,v in r.items() if k not in('J','T')})+'\n')
for r in cache.values():r['J'],r['T']=score(r['m'])
KS=['Ep','Ejog','Emeta_max','T1','T2','T3','L1','L2','L3','B1','B2','B3','D1','D3']
def show(r):print(time.strftime('%H:%M'),r['tag'],tuple(r['x']),round(r['J'],1),{k:round(v,1) for k,v in r['T'].items() if v>0.05},{k:round(r['m'].get(k,0),1) for k in KS},flush=True)
def clip(x):return [min(HI[i],max(LO[i],x[i])) for i in range(NP)]
def f(x):
  x=tuple(round(v,3) for v in clip(x))
  if x in cache:return cache[x]['J']
  tag='n%03d'%sum(not r['tag'].startswith('otim5') for r in cache.values());t0=time.time()
  o5.evaluate(list(x),tag);m=metrics(f'{o5.OUT}/{tag}');J,T=score(m)
  r={'x':list(x),'m':m,'tag':tag,'s':round(time.time()-t0)};open(LOG,'a').write(json.dumps(r)+'\n');r['J'],r['T']=J,T;cache[x]=r;show(r);return J
if __name__=='__main__':
  budget=int(sys.argv[1]) if len(sys.argv)>1 else 20
  print('--- rodada 5 com a nota nova (5 melhores):',flush=True)
  for r in sorted(cache.values(),key=lambda r:r['J'])[:5]:show(r)
  n0=len(cache)
  for p in([1.08,1.05,1.06,0.01],[1.1,1.12,1.15,0.01],[1.05,1.12,1.22,0.008]):f(p)
  step=[0.1,0.08,0.08,0.005]
  while len(cache)-n0<budget:
    best=min(cache.values(),key=lambda r:r['J']);x=best['x'];imp=False
    for i in range(NP):
      for sg in(1,-1):
        if len(cache)-n0>=budget:break
        y=list(x);y[i]+=sg*step[i]
        if f(y)<best['J']-1e-9:imp=True;break
      if imp:break
    if not imp:step=[s/2 for s in step]
    if max(s/(HI[i]-LO[i]) for i,s in enumerate(step))<0.01:break
  best=min(cache.values(),key=lambda r:r['J']);print('MELHOR',best['x'],best['tag'],round(best['J'],2),{k:round(v,1) for k,v in best['T'].items()},{k:round(v,1) for k,v in best['m'].items() if not k.startswith('E_')},flush=True)
