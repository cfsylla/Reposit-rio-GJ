# Etapa 7 (2ª rodada, OK do Carlos 30/11): um nível por tipo de luta + alvos por tipo, tirados das decisões da ETAPA1.
# Parâmetros: ks (nível das simples), re/ro/rb (degrau simples→elite, elite→ordem, ordem→boss; ≥1 trava a ordem), g (degrau entre mapas), α.
# Alvos: (1) boss ≥ 50% das mortes; (2) simples entre 3% e 10% das mortes; (3) elite+ordem ≥ simples nas mortes;
# (4) derrota por luta: mapa 1 ≤ mapa 2 ≤ mapa 3 e simples ≤ elite ≤ ordem ≤ boss; diagonal simples M2 ≈ elite M1, elite M2 ≈ ordem M1;
# (5) jogo base igual a hoje ±6; (6) endgame 40–70% por nível. Mortes e derrotas por luta: base + endgame juntos. Raids/Titãs fora das regras de ordem.
import json,os,sys,subprocess,random,collections,concurrent.futures as cf,time,glob
R='/home/user/Reposit-rio-GJ';os.chdir(R)
OUT='balance/out/otim2';os.makedirs(OUT,exist_ok=True)
DATA=json.load(open('balance/calibracao/modelo_dados.json'))
DECKS=sorted({l.split()[2] for l in open('balance/out/endgame/e13_m3_jobs.txt')})
BASE=[('B1n0',1,'nodes0'),('B1n5',1,'nodes5'),('B2n10',2,'nodes10'),('B3n15',3,'nodes15')]
BSEEDS='1-8';ESEEDS='1-6';LEVELS=[1,4,7,10,13,16]
EJOBS={}
for l in open('balance/out/endgame/e9_jobs.txt'):
  p=l.split();lv=int(p[0][4:])
  if lv in LEVELS:EJOBS[(lv,p[2])]=(p[1],p[5:])
def kt(x):ks,re_,ro,rb=x[:4];return [ks,ks*re_,ks*re_*ro,ks*re_*ro*rb]
def variant(x):
  return {'aiTune':{'enabled':False},'challengeTune':{'globalScale':0.01},
   'powerModel':{'on':True,'kt':[round(v,4) for v in kt(x)],'g':x[4],'alpha':x[5],'f50':{t:{'k':v['k'],'v':v['v']} for t,v in DATA['f50'].items()},'tree':DATA['tree']}}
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
  return metrics(lambda pat:load(f'{d}/{pat}'))
def load(pat):
  out=[]
  for fn in glob.glob(pat):
    for l in open(fn):out.append(json.loads(l))
  return out
def w(rs):return 100*sum(r['result']=='victory' for r in rs)/len(rs) if rs else float('nan')
def tipo(f):
  if f.get('event'):return None
  if f.get('raid') or f.get('campaign')=='monsters':return 'raid'
  if f['type']=='boss':return 'boss'
  if f.get('campaign') in('blackfang','dawncrest'):return 'ordem'
  return 'elite' if f['type']=='elite' else 'simples'
def metrics(L):
  m={};allr=[]
  for g,_,_ in BASE:rs=L(f'{g}_*.jsonl');m[g]=w(rs);allr+=rs
  E=[]
  for lv in LEVELS:rs=L(f'E{lv:02d}_*.jsonl');m[f'E{lv}']=w(rs);E+=rs
  m['Emedia']=w(E);allr+=E
  dt=collections.Counter();lr=collections.defaultdict(lambda:[0,0])
  for r in allr:
    last=None
    for f in r['fights']:
      t=tipo(f)
      if t:lr[(f['act'],t)][0]+=1;lr[(f['act'],t)][1]+=f['result']!='win';last=t if f['result']!='win' else last
    if r['result']!='victory' and last:dt[last]+=1
  n=sum(dt.values()) or 1
  for t in['simples','elite','ordem','raid','boss']:m['M_'+t]=100*dt[t]/n
  for (a,t),(c,l) in lr.items():m[f'L{a}_{t}']=100*l/max(1,c)
  return m
def baseline():
  def sel(pat,seeds):return [r for r in load(pat) if r['seed'] in seeds]
  O='balance/out/endgame/'
  P={'B1n0':(O+'e13_ref/B1iaoffn0_*',9),'B1n5':(O+'e13_ref/B1iaoffn5_*',9),'B2n10':(O+'e11_ref/B2hojen10_*',9),'B3n15':(O+'e11_ref/B3hojen15_*',9)}
  for lv in LEVELS:P[f'E{lv:02d}']=(O+f'e9_ref/A63N{lv:02d}_*',7)
  def L(pat):
    k=pat.split('_')[0];k='B'+k[1:] if k.startswith('B') else k;src,mx=P[k];return sel(src,range(1,mx))
  return metrics(L)
B0=baseline()
TY=['simples','elite','ordem','boss']
def gap(a,b,s):return ((a-b)/s)**2 if a>b else 0  # penaliza a > b
def score(m,detail=False):
  T=collections.OrderedDict()
  T['base']=sum(((m[g]-B0[g])/6)**2 for g,_,_ in BASE)
  e=0
  for lv in LEVELS:
    v=m[f'E{lv}'];e+=((40-v)/4)**2 if v<40 else ((v-70)/4)**2 if v>70 else 0;e+=((v-55)/20)**2
  T['endgame']=e
  T['boss_muro']=gap(50,m['M_boss'],5)
  T['simples_mata']=gap(3,m['M_simples'],0.5)+gap(m['M_simples'],10,2)  # peso maior (12:20): com 1,5 o otimizador ignorava este alvo
  T['elite_ordem']=gap(m['M_simples'],m['M_elite']+m['M_ordem'],3)
  L=lambda a,t:m.get(f'L{a}_{t}',0.0)
  T['mapas']=sum(gap(L(a,t),L(a+1,t),1.5) for t in TY for a in(1,2))
  T['tipos']=sum(gap(L(a,TY[i]),L(a,TY[i+1]),1.5) for a in(1,2,3) for i in range(3))
  T['diagonal']=((L(2,'simples')-L(1,'elite'))/2)**2+((L(2,'elite')-L(1,'ordem'))/2)**2
  return (sum(T.values()),T) if detail else sum(T.values())
LO=[0.30,1.0,1.0,1.0,1.0,0.3];HI=[0.80,1.3,1.3,1.8,1.2,0.7]
def clip(x):return [min(HI[i],max(LO[i],x[i])) for i in range(6)]
LOG='balance/calibracao/otim2_log.jsonl';cache={}
if os.path.exists(LOG):
  for l in open(LOG):r=json.loads(l);cache[tuple(r['x'])]=r
for r in cache.values():r['J'],r['T']=score(r['m'],True)  # alvo revisado: recalcula a nota das avaliações já feitas
def f(x):
  x=tuple(round(v,3) for v in clip(x))
  if x in cache:return cache[x]['J']
  tag='ev%03d'%len(cache);t=time.time();m=evaluate(list(x),tag);J,T=score(m,True)
  r={'x':list(x),'kt':kt(x),'J':J,'T':T,'m':m,'tag':tag,'s':round(time.time()-t)};cache[x]=r;open(LOG,'a').write(json.dumps(r)+'\n')
  print(tag,x,round(J,1),{k:round(v,1) for k,v in T.items()},{k:round(v) for k,v in m.items() if not k.startswith('L')},r['s'],'s',flush=True);return J
if __name__=='__main__':
  J0,T0=score(B0,True)
  print('hoje (mesmas seeds):',round(J0,1),{k:round(v,1) for k,v in T0.items()},{k:round(v,1) for k,v in B0.items()},flush=True)
  if len(sys.argv)>1 and sys.argv[1]=='hoje':sys.exit()
  budget=int(sys.argv[1]) if len(sys.argv)>1 else 75
  X0=[[0.541,1.064,1.064,1.117,1.064,0.5],[0.40,1.075,1.075,1.519,1.075,0.347]]
  random.seed(11);N=14;perm=[random.sample(range(N),N) for _ in range(6)]
  pts=X0+[[LO[i]+(perm[i][j]+random.random())/N*(HI[i]-LO[i]) for i in range(6)] for j in range(N)]
  for p in pts:f(p)
  step=[0.08,0.06,0.06,0.12,0.04,0.1]
  while len(cache)<budget:
    best=min(cache.values(),key=lambda r:r['J']);x=best['x'];improved=False
    for i in range(6):
      for sgn in(1,-1):
        if len(cache)>=budget:break
        y=list(x);y[i]+=sgn*step[i]
        if f(y)<best['J']-1e-9:improved=True;break
      if improved:break
    if not improved:step=[s/2 for s in step]
    if max(s/(HI[i]-LO[i]) for i,s in enumerate(step))<0.01:break
  best=min(cache.values(),key=lambda r:r['J']);print('MELHOR',best['x'],best['kt'],best['J'],best['T'],flush=True)
