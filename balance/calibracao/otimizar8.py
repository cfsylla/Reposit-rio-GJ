# Rodada 8 (03/12, aprovada pelo Carlos): parte do melhor da rodada 7 (boss ×1.025, elite travada 1.0, +1% por desafio acima do 11º).
# Alavancas: x0 = força de todos os bosses; x1 = força extra só do boss do mapa 2 (elite > boss no mapa 2 nos níveis 7–18);
#   x2 = fator dos níveis 12–15 (salto de facilidade a partir do 12); x3 = fator dos níveis 16–18; x4 = fator do nível 1 (pior nível dos prontos).
# Mesmas metas e mesma nota da rodada 7.
import json,os,sys,collections,time,importlib.util
R='/home/user/Reposit-rio-GJ';os.chdir(R)
a_=sys.argv;sys.argv=[a_[0]]
sp=importlib.util.spec_from_file_location('o6','balance/calibracao/otimizar6.py');o6=importlib.util.module_from_spec(sp);sp.loader.exec_module(o6)
sys.argv=a_
o5=o6.o5;o5.OUT='balance/out/otim8';os.makedirs(o5.OUT,exist_ok=True)
LEVELS,gap,metrics=o5.LEVELS,o5.gap,o6.metrics
NP=5;LO=[0.95,1.0,1.0,0.95,0.8];HI=[1.3,1.5,1.3,1.25,1.0]
def variant(x):
  lk={str(lv):round(x[2],4) for lv in range(12,16)};lk.update({str(lv):round(x[3],4) for lv in range(16,19)});lk['1']=round(x[4],4)
  return {'aiTune':{'enabled':False},'challengeTune':{'globalScale':0.005,'mapBoost':[1.1,1.12,1.15],'bossBoost':round(x[0],4),'eliteBoost':1.0,'bossMap':[1,round(x[1],4),1],'levelK':lk}}
o5.variant=variant
BAND={'a':(1,4),'b':(7,10),'c':(13,16)}
def score(m):
  T=collections.OrderedDict()
  T['prontos']=gap(10,m['Ep'],2.2)+sum(gap(5,m[f'Ep{lv}'],2.2) for lv in LEVELS)+gap(m['Ep'],30,1.5)
  T['jogador']=gap(25,m['Ejog'],4)+gap(m['Ejog'],50,2.5);T['meta']=gap(70,m['Emeta_max'],4)+gap(m['Emeta_max'],80,2.2)
  T['mapa1']=gap(m['T1'],35,3)+gap(25,m['T1'],2)
  for b in BAND:
    for k,mg,s in(('T',2,3),('L',0.2,0.5),('B',2,3)):
      T['escada_'+k+b]=gap(m[k+b+'1']+mg,m[k+b+'2'],s)+gap(m[k+b+'2']+mg,m[k+b+'3'],s)
    # boss mais forte que elite, em cada mapa
    T['boss>elite_'+b]=sum(gap(m[f'El{b}{a}']+2,m[f'B{b}{a}'],2) for a in(1,2,3))
  W={b:sum(m[f'Ep{lv}'] for lv in v)/2 for b,v in BAND.items()}
  T['nao_amolece']=gap(W['b'],W['a']+3,2)+gap(W['c'],W['b']+3,2)
  T['salto3']=gap(m['T3'],m['T2']+10,2)+gap(m['L3'],2*m['L2'],0.3)
  T['mortes']=gap(15,m['D1'],3)+gap(20,m['D3'],3)
  return sum(T.values()),T
LOG='balance/calibracao/otim8_log.jsonl';cache={}
if os.path.exists(LOG):
  for l in open(LOG):
    r=json.loads(l)
    r['m']=metrics(f'{o5.OUT}/{r["tag"]}');cache[tuple(r['x'])]=r
for r in cache.values():r['J'],r['T']=score(r['m'])
KS=['Ep','Ep1','Ep16','Ejog','Emeta_max','T1','L1','L2','L3','B1','B2','B3','El1','El2','El3','D1','D3']
def show(r):print(time.strftime('%H:%M'),r['tag'],tuple(r['x']),round(r['J'],1),{k:round(v,1) for k,v in r['T'].items() if v>0.05},{k:round(r['m'].get(k,0),1) for k in KS},r.get('s'),'s',flush=True)
def clip(x):return [min(HI[i],max(LO[i],x[i])) for i in range(NP)]
def f(x):
  x=tuple(round(v,4) for v in clip(x))
  if x in cache:return cache[x]['J']
  tag='p%03d'%(sum(1 for _ in open(LOG)) if os.path.exists(LOG) else 0);t0=time.time()
  o5.evaluate(list(x),tag);m=metrics(f'{o5.OUT}/{tag}');J,T=score(m)
  r={'x':list(x),'m':m,'tag':tag,'s':round(time.time()-t0)};open(LOG,'a').write(json.dumps(r)+'\n');r['J'],r['T']=J,T;cache[x]=r;show(r);return J
if __name__=='__main__':
  budget=int(sys.argv[1]) if len(sys.argv)>1 else 24
  for p in([1.025,1.0,1.03,1.06,1.0],[1.025,1.15,1.08,1.04,0.92],[1.0,1.2,1.12,1.02,0.9]):f(p)
  step=[0.04,0.08,0.04,0.04,0.04]
  n0=len(cache)
  while len(cache)<budget:
    best=min(cache.values(),key=lambda r:r['J']);x=best['x'];imp=False
    for i in range(NP):
      for sg in(1,-1):
        if len(cache)>=budget:break
        y=list(x);y[i]+=sg*step[i]
        if f(y)<best['J']-1e-9:imp=True;break
      if imp:break
    if not imp:step=[s/2 for s in step]
    if max(step[i]/(HI[i]-LO[i]) for i in range(NP))<0.01:break
  best=min(cache.values(),key=lambda r:r['J']);print('MELHOR',best['x'],best['tag'],round(best['J'],2),{k:round(v,1) for k,v in best['T'].items()},{k:round(v,1) for k,v in best['m'].items() if not k.startswith('E_')},flush=True)
