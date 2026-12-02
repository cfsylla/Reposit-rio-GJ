# Rodada 7 (02/12, aprovado pelo Carlos): base = opção A da rodada 6 (mapBoost 1.10/1.12/1.15, escala 0,5% por desafio), fixa.
# Alavancas novas (só endgame, cópia de teste): b = força dos bosses, e = força das elites, ls = escala extra por desafio acima do 11º.
# Metas: prontos média ≥ 10% e cada nível ≥ 5% · jogador 25–50% (meta revista pelo Carlos) · melhor meta 70–80%;
#   escada mapa 1 < 2 < 3 em cada faixa de nível; dentro de cada mapa e faixa: boss mais forte que elite (perde mais para boss);
#   o endgame não amolece com o nível: vitórias dos prontos no fim (13–16) ≤ meio (7–10) + 3 e meio ≤ começo (1–4) + 3;
#   na dúvida, errar para o lado difícil pesa menos.
import json,os,sys,collections,time,importlib.util
R='/home/user/Reposit-rio-GJ';os.chdir(R)
a_=sys.argv;sys.argv=[a_[0]]
sp=importlib.util.spec_from_file_location('o6','balance/calibracao/otimizar6.py');o6=importlib.util.module_from_spec(sp);sp.loader.exec_module(o6)
sys.argv=a_
o5=o6.o5;o5.OUT='balance/out/otim7';os.makedirs(o5.OUT,exist_ok=True)
LEVELS,gap,metrics=o5.LEVELS,o5.gap,o6.metrics
# (02/12, Carlos) elite travada em 1,0: só o boss fica mais forte
NP=3;LO=[0.9,1.0,0.0];HI=[1.8,1.0,0.04]
def variant(x):return {'aiTune':{'enabled':False},'challengeTune':{'globalScale':0.005,'mapBoost':[1.1,1.12,1.15],'bossBoost':round(x[0],3),'eliteBoost':round(x[1],3),'lateScale':round(x[2],4)}}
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
LOG='balance/calibracao/otim7_log.jsonl';cache={}
if os.path.exists(LOG):
  for l in open(LOG):
    r=json.loads(l)
    if r['x'][1]!=1:continue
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
  for p in([1,1,0],[1.25,1,0.01],[1.45,1,0.01],[1.25,1,0.025]):f(p)
  step=[0.12,0,0.008]
  n0=len(cache)
  while len(cache)<budget:
    best=min(cache.values(),key=lambda r:r['J']);x=best['x'];imp=False
    for i in(0,2):
      for sg in(1,-1):
        if len(cache)>=budget:break
        y=list(x);y[i]+=sg*step[i]
        if f(y)<best['J']-1e-9:imp=True;break
      if imp:break
    if not imp:step=[s/2 for s in step]
    if max(step[i]/(HI[i]-LO[i]) for i in(0,2))<0.01:break
  best=min(cache.values(),key=lambda r:r['J']);print('MELHOR',best['x'],best['tag'],round(best['J'],2),{k:round(v,1) for k,v in best['T'].items()},{k:round(v,1) for k,v in best['m'].items() if not k.startswith('E_')},flush=True)
