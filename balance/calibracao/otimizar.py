# Etapa 7: otimizador do modelo de poder (k, g, W, α).
# Alvos (decididos pelo Carlos): jogo base preservado (mesmas seeds de hoje, ±6 pontos), endgame entre 40% e 70% em todos os níveis,
# boss como muro (maioria das derrotas do endgame), α entre 0,3 e 0,7. IA inimiga como hoje (níveis desligados), escala de 1% por desafio.
import json,os,sys,subprocess,math,random,collections,concurrent.futures as cf,time,glob
R='/home/user/Reposit-rio-GJ';os.chdir(R)
OUT='balance/out/otim';os.makedirs(OUT,exist_ok=True)
DATA=json.load(open('balance/calibracao/modelo_dados.json'))
DECKS=sorted({l.split()[2] for l in open('balance/out/endgame/e13_m3_jobs.txt')})
BASE=[('B1n0',1,'nodes0'),('B1n5',1,'nodes5'),('B2n10',2,'nodes10'),('B3n15',3,'nodes15')]
BSEEDS='1-8';ESEEDS='1-6';LEVELS=[1,4,7,10,13,16]
EJOBS={}
for l in open('balance/out/endgame/e9_jobs.txt'):
  p=l.split();lv=int(p[0][4:])
  if lv in LEVELS:EJOBS[(lv,p[2])]=(p[1],[x for x in p[5:]])
def variant(x):
  return {'aiTune':{'enabled':False},'challengeTune':{'globalScale':0.01},
   'powerModel':{'on':True,'k':x[0],'g':x[1],'W':x[2],'alpha':x[3],'f50':{t:{'k':v['k'],'v':v['v']} for t,v in DATA['f50'].items()},'tree':DATA['tree']}}
def run(cmd,env):
  e=dict(os.environ);e.update(env);subprocess.run(cmd,env=e,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def evaluate(x,tag):
  d=f'{OUT}/{tag}';os.makedirs(d,exist_ok=True);vf=f'{d}/variant.json';json.dump(variant(x),open(vf,'w'))
  jobs=[]
  for g,m,tree in BASE:
    for dk in DECKS:
      f=f'{d}/{g}_{dk}.jsonl'
      if not os.path.exists(f):jobs.append((['node','balance/sim/run.cjs','--decks',dk,'--seeds',BSEEDS,'--tree',tree,'--treebuy','all','--events','safe','--shop','balanced','--out',f],{'GJ_ROOT':'game_v65_teste','GJ_MAPS':str(m),'GJ_TREE_VARIANT':vf}))
  for (lv,dk),(tree,extra) in EJOBS.items():
    f=f'{d}/E{lv:02d}_{dk}.jsonl'
    if not os.path.exists(f):jobs.append((['node','balance/sim/run.cjs','--decks',dk,'--seeds',ESEEDS,'--tree',tree,'--treebuy','all','--events','safe','--shop','balanced']+extra+['--out',f],{'GJ_ROOT':'game_v65_teste','GJ_TREE_VARIANT':vf}))
  jobs.sort(key=lambda j:0 if os.path.basename(j[0][-1]).startswith('E') else 1)
  with cf.ThreadPoolExecutor(4) as ex:list(ex.map(lambda j:run(*j),jobs))
  return metrics(d)
def load(pat):
  R_=[]
  for fn in glob.glob(pat):
    for l in open(fn):R_.append(json.loads(l))
  return R_
def w(R_):return 100*sum(r['result']=='victory' for r in R_)/len(R_) if R_ else float('nan')
def bossshare(R_):
  dead=[r for r in R_ if r['result']!='victory' and r.get('deathAt')];return 100*sum(r['deathAt']['type']=='boss' for r in dead)/max(1,len(dead))
def metrics(d):
  m={g:w(load(f'{d}/{g}_*.jsonl')) for g,_,_ in BASE}
  E=[];
  for lv in LEVELS:R_=load(f'{d}/E{lv:02d}_*.jsonl');m[f'E{lv}']=w(R_);E+=R_
  m['Emedia']=w(E);m['Eboss']=bossshare(E)
  return m
# referência de hoje com as mesmas seeds
def baseline():
  def sel(pat,seeds):return [r for r in load(pat) if r['seed'] in seeds]
  b={'B1n0':w(sel('balance/out/endgame/e13_ref/B1iaoffn0_*',range(1,9))),'B1n5':w(sel('balance/out/endgame/e13_ref/B1iaoffn5_*',range(1,9))),
     'B2n10':w(sel('balance/out/endgame/e11_ref/B2hojen10_*',range(1,9))),'B3n15':w(sel('balance/out/endgame/e11_ref/B3hojen15_*',range(1,9)))}
  E=[]
  for lv in LEVELS:R_=sel(f'balance/out/endgame/e9_ref/A63N{lv:02d}_*',range(1,7));b[f'E{lv}']=w(R_);E+=R_
  b['Emedia']=w(E);b['Eboss']=bossshare(E);return b
B0=baseline()
def score(m):
  J=0
  for g,_,_ in BASE:J+=((m[g]-B0[g])/6)**2
  for lv in LEVELS:
    v=m[f'E{lv}'];J+=((40-v)/4)**2 if v<40 else ((v-70)/4)**2 if v>70 else 0;J+=((v-55)/20)**2
  if m['Eboss']<50:J+=((50-m['Eboss'])/5)**2
  return J
LO=[0.40,1.0,1.0,0.3];HI=[0.80,1.20,1.60,0.7]  # faixa em volta do jogo de hoje (k 0,54; g 1,06; W 1,05)
def clip(x):return [min(HI[i],max(LO[i],x[i])) for i in range(4)]
LOG='balance/calibracao/otim_log.jsonl'
cache={}
if os.path.exists(LOG):
  for l in open(LOG):r=json.loads(l);cache[tuple(r['x'])]=r
def f(x):
  x=tuple(round(v,3) for v in clip(x))
  if x in cache:return cache[x]['J']
  tag='ev%03d'%len(cache);t=time.time();m=evaluate(list(x),tag);J=score(m)
  r={'x':list(x),'J':J,'m':m,'tag':tag,'s':round(time.time()-t)};cache[x]=r;open(LOG,'a').write(json.dumps(r)+'\n')
  print(tag,x,round(J,2),{k:round(v) for k,v in m.items()},r['s'],'s',flush=True);return J
if __name__=='__main__':
  print('hoje (mesmas seeds):',{k:round(v) for k,v in B0.items()},flush=True)
  x0=[float(v) for v in sys.argv[1].split(',')] if len(sys.argv)>1 else [0.6,1.1,1.2,0.5]
  budget=int(sys.argv[2]) if len(sys.argv)>2 else 40
  random.seed(7);N=9;perm=[random.sample(range(N),N) for _ in range(4)]
  pts=[x0]+[[LO[i]+(perm[i][j]+random.random())/N*(HI[i]-LO[i]) for i in range(4)] for j in range(N)]  # hipercubo latino
  for p in pts:f(p)
  # busca local por coordenadas com passo decrescente, a partir do melhor
  step=[0.08,0.04,0.08,0.1]
  while len(cache)<budget:
    best=min(cache.values(),key=lambda r:r['J']);x=best['x'];improved=False
    for i in range(4):
      for sgn in(1,-1):
        if len(cache)>=budget:break
        y=list(x);y[i]+=sgn*step[i]
        if f(y)<best['J']-1e-9:improved=True;break
      if improved:break
    if not improved:step=[s/2 for s in step]
    if max(s/(HI[i]-LO[i]) for i,s in enumerate(step))<0.01:break
  best=min(cache.values(),key=lambda r:r['J']);print('MELHOR',best['x'],best['J'],best['m'],flush=True)
