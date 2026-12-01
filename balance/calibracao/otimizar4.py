# Rodada 4 (01/12, direção do Carlos): jogo base mais difícil, endgame calibrado pelos decks CUSTOM, escala por desafio cheia.
# Parâmetros (8): ks, re, ro, rb (nível das simples e degraus simples→elite→ordem→boss), g (degrau entre mapas), α (peso da árvore),
#   b1 (boss do mapa 1, ≤ 1) e b3 (boss do mapa 3, ≥ 1, alavanca nova).
# Alvos do jogo base (runs de 3 mapas com 0/10/20/30 nós):
#   simples 3–10% das mortes · elite+ordem ≥ simples · boss ≥ 50% das mortes · mapa 1 ≤ 2 ≤ 3 por tipo, boss incluído ·
#   simples ≤ elite ≤ ordem ≤ boss em cada mapa · diagonal · mapas 1–2 com desafio (elite/ordem perdem algumas lutas) ·
#   true boss > boss final normal · árvore vazia (0 nós) entre 3% e 10% de vitória.
# Alvos do endgame (escala cheia; teto de árvore por nível, método e9):
#   24 prontos (12 medidos + 12 interpolados): média ≥ 10% e cada nível ≥ 5% · custom de jogador: média 35–60% · melhor custom meta: 70–80%.
import json,os,sys,subprocess,random,collections,concurrent.futures as cf,time,glob
R='/home/user/Reposit-rio-GJ';os.chdir(R)
OUT='balance/out/otim4';os.makedirs(OUT,exist_ok=True)
DATA=json.load(open('balance/calibracao/modelo_dados.json'))
# 24 prontos ordenados pela força no endgame de hoje (r3b). Mede-se 1º, 3º, 5º… de cima e 24º, 22º, 20º… de baixo (ideia do Carlos);
# os não medidos são a média do vizinho de cima e do de baixo.
RANK=['fireline','astral','dark_court','verdant','swift','meowri_band','fortress','quake','high_court','keen','corsair','arcane','vanguard','dawncrest_choir','centaur_charge','outlaws','north','executioners','blades','goblin_horde','balanced','blackfang_war','forest_guard','greenskins']
MEAS=[0,2,4,6,8,10,13,15,17,19,21,23];PRE=[RANK[i] for i in MEAS]
def full24(vals):
  # vals: dict deck→% (só os medidos). Devolve a média dos 24, com os não medidos interpolados entre vizinhos medidos.
  out=[]
  for i,dk in enumerate(RANK):
    if dk in vals:out.append(vals[dk]);continue
    up=max(j for j in MEAS if j<i);dn=min(j for j in MEAS if j>i);out.append((vals[RANK[up]]+vals[RANK[dn]])/2)
  return sum(out)/len(out)
J={d['id']:d for d in json.load(open('balance/custom/decks_jogadores.json'))['decks']}
C={d['id']:d for d in json.load(open('balance/custom/decks_custom.json'))['decks']}
L={d['id']:d for d in json.load(open('balance/custom/decks_lendario.json'))['decks']}
META=[L['custom1L'],L['custom2L']]+[C[k] for k in['custom3','custom4','custom5','custom6']]
PLAY=[J[k] for k in['jog1','jog2','jog3','jog4','jog5']]+[L['jog6L']]
DF=os.path.abspath(f'{OUT}/decks.json');json.dump({'decks':[{'id':d['id'],'counts':d['counts'],'startRelic':d['startRelic']} for d in META+PLAY]},open(DF,'w'))
MID=[d['id'] for d in META];PID=[d['id'] for d in PLAY]
BASE=[('B3n0','nodes0'),('B3n10','nodes10'),('B3n20','nodes20'),('B3n30','nodes30')]
BSEEDS='1-8';ESEEDS='1-6';CSEEDS='1-4';LEVELS=[1,4,7,10,13,16]
EL={}
for l in open('balance/out/endgame/e9_jobs.txt'):
  p=l.split();EL[int(p[0][4:])]=(p[1],p[5:])
NP=8
def kt(x):ks,re_,ro,rb=x[:4];return [ks,ks*re_,ks*re_*ro,ks*re_*ro*rb]
def variant(x):
  return {'aiTune':{'enabled':False},'challengeTune':{'globalScale':0.01},
   'powerModel':{'on':True,'kt':[round(v,4) for v in kt(x)],'g':x[4],'alpha':x[5],'b1':x[6],'b3':x[7],'f50':{t:{'k':v['k'],'v':v['v']} for t,v in DATA['f50'].items()},'tree':DATA['tree']}}
def run(cmd,env,out):
  if os.path.exists(out):return
  e=dict(os.environ);e.update(env);subprocess.run(cmd+['--out',out+'.tmp'],env=e,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  if os.path.exists(out+'.tmp'):os.rename(out+'.tmp',out)
SIM=['node','balance/sim/run.cjs','--treebuy','all','--events','safe','--shop','balanced']
def evaluate(x,tag):
  d=f'{OUT}/{tag}';os.makedirs(d,exist_ok=True);vf=os.path.abspath(f'{d}/variant.json');json.dump(variant(x),open(vf,'w'))
  env={'GJ_ROOT':'game_v65_teste','GJ_TREE_VARIANT':vf,'GJ_DECKS':DF};jobs=[]
  for lv in LEVELS:
    cap,args=EL[lv]
    for dk in PRE:jobs.append((SIM+['--decks',dk,'--seeds',ESEEDS,'--tree',cap]+args,env,f'{d}/E{lv:02d}_{dk}.jsonl'))
    for dk in MID+PID:jobs.append((SIM+['--decks',dk,'--seeds',CSEEDS,'--tree',cap]+args,env,f'{d}/E{lv:02d}_{dk}.jsonl'))
  for g,tree in BASE:
    for dk in PRE:jobs.append((SIM+['--decks',dk,'--seeds',BSEEDS,'--tree',tree],dict(env,GJ_MAPS='3'),f'{d}/{g}_{dk}.jsonl'))
  with cf.ThreadPoolExecutor(4) as ex:list(ex.map(lambda j:run(*j),jobs))
  return metrics(d)
def load(fs):
  out=[]
  for fn in fs:
    if os.path.exists(fn):
      for l in open(fn):out.append(json.loads(l))
  return out
def w(rs):return 100*sum(r['result']=='victory' for r in rs)/len(rs) if rs else float('nan')
def tipo(f,camps):
  if f.get('event'):return None
  if f.get('raid') or (f.get('campaign')=='monsters' and f['type']!='boss'):return 'raid'
  if f['type']=='boss':
    if f['act']==3 and len(camps)==3 and len(set(camps))==1 and camps[0] in('blackfang','dawncrest','monsters','ironbound'):return 'trueboss'
    return 'boss'
  if f.get('campaign') in('blackfang','dawncrest'):return 'ordem'
  return 'elite' if f['type']=='elite' else 'simples'
def metrics(d):
  m={};B=[]
  for g,_ in BASE:rs=load(glob.glob(f'{d}/{g}_*.jsonl'));m[g]=w(rs);B+=rs
  dt=collections.Counter();lr=collections.defaultdict(lambda:[0,0])
  for r in B:
    camps=[f.get('campaign') for f in r['fights'] if f['type']=='boss'];last=None
    for f in r['fights']:
      t=tipo(f,camps)
      if not t:continue
      lr[(f['act'],t)][0]+=1;lr[(f['act'],t)][1]+=f['result']!='win'
      if f['result']!='win':last=t
    if r['result']!='victory' and last:dt['boss' if last=='trueboss' else last]+=1
  n=sum(dt.values()) or 1
  for t in['simples','elite','ordem','raid','boss']:m['M_'+t]=100*dt[t]/n
  for (a,t),(c,l) in lr.items():m[f'L{a}_{t}']=100*l/max(1,c);m[f'N{a}_{t}']=c
  for lv in LEVELS:m[f'Ep{lv}']=full24({dk:w(load([f'{d}/E{lv:02d}_{dk}.jsonl'])) for dk in PRE})
  m['Ep']=sum(m[f'Ep{lv}'] for lv in LEVELS)/len(LEVELS)
  for dk in MID+PID:m['E_'+dk]=w(load([f'{d}/E{lv:02d}_{dk}.jsonl' for lv in LEVELS]))
  m['Ejog']=sum(m['E_'+k] for k in PID)/len(PID);m['Emeta_max']=max(m['E_'+k] for k in MID);m['Emeta']=sum(m['E_'+k] for k in MID)/len(MID)
  return m
TY=['simples','elite','ordem','boss']
def gap(a,b,s):return ((a-b)/s)**2 if a>b else 0  # penaliza a > b
def band(v,lo,hi,s):return gap(lo,v,s)+gap(v,hi,s)
def score(m,detail=False):
  T=collections.OrderedDict();Lr=lambda a,t:m.get(f'L{a}_{t}',0.0)
  T['simples_mata']=band(m['M_simples'],3,10,0.5)
  T['elite_ordem']=gap(m['M_simples'],m['M_elite']+m['M_ordem'],3)
  T['boss_muro']=gap(50,m['M_boss'],5)
  T['mapas']=sum(gap(Lr(a,t),Lr(a+1,t),1.5) for t in TY for a in(1,2))
  T['tipos']=sum(gap(Lr(a,TY[i]),Lr(a,TY[i+1]),1.5) for a in(1,2,3) for i in range(3))
  T['diagonal']=((Lr(2,'simples')-Lr(1,'elite'))/2)**2+((Lr(2,'elite')-Lr(1,'ordem'))/2)**2
  T['desafio_m12']=gap(2,Lr(1,'elite'),1)+gap(3,Lr(1,'ordem'),1)+gap(3,Lr(2,'elite'),1)+gap(5,Lr(2,'ordem'),1)
  T['trueboss']=gap(Lr(3,'boss')+10,Lr(3,'trueboss'),3) if m.get('N3_trueboss',0)>=20 else 0
  T['arvore_vazia']=band(m['B3n0'],3,10,1.5)
  T['prontos']=gap(10,m['Ep'],1.5)+sum(gap(5,m[f'Ep{lv}'],1.5) for lv in LEVELS)
  T['custom_jogador']=band(m['Ejog'],35,60,3)  # 35–60% (Carlos, 01/12: afrouxado de 40–60)
  T['custom_meta']=band(m['Emeta_max'],70,80,3)
  return (sum(T.values()),T) if detail else sum(T.values())
LO=[0.45,1.0,1.0,1.0,1.0,0.3,0.6,1.0];HI=[0.85,1.3,1.3,1.8,1.2,0.7,1.0,1.6]
def clip(x):return [min(HI[i],max(LO[i],x[i])) for i in range(NP)]
LOG='balance/calibracao/otim4_log.jsonl';cache={}
if os.path.exists(LOG):
  for l in open(LOG):r=json.loads(l);cache[tuple(r['x'])]=r
for r in cache.values():r['J'],r['T']=score(r['m'],True)
def f(x):
  x=tuple(round(v,3) for v in clip(x))
  if x in cache:return cache[x]['J']
  tag='ev%03d'%len(cache);t=time.time();m=evaluate(list(x),tag);J,T=score(m,True)
  r={'x':list(x),'kt':kt(x),'J':J,'T':T,'m':m,'tag':tag,'s':round(time.time()-t)};cache[x]=r;open(LOG,'a').write(json.dumps(r)+'\n')
  keys=['B3n0','B3n10','B3n20','B3n30','M_simples','M_elite','M_ordem','M_boss','Ep','Ejog','Emeta','Emeta_max','L1_boss','L2_boss','L3_boss','L3_trueboss']
  print(tag,x,round(J,1),{k:round(v,1) for k,v in T.items()},{k:round(m.get(k,0)) for k in keys},r['s'],'s',flush=True);return J
if __name__=='__main__':
  budget=int(sys.argv[1]) if len(sys.argv)>1 else 40
  # pontos de partida: C da rodada 2 (simples matava 4%), C ajustada, e C com boss do mapa 3 reforçado
  X0=[[0.555,1.058,1.0,1.427,1.021,0.491,1.0,1.0],[0.555,1.058,1.0,1.427,1.021,0.491,0.9,1.0],[0.555,1.058,1.0,1.427,1.021,0.491,0.9,1.25],[0.62,1.058,1.05,1.35,1.05,0.491,0.9,1.25]]
  random.seed(4);N=8;perm=[random.sample(range(N),N) for _ in range(NP)]
  pts=X0+[[LO[i]+(perm[i][j]+random.random())/N*(HI[i]-LO[i]) for i in range(NP)] for j in range(N)]
  for p in pts:f(p)
  step=[0.05,0.05,0.05,0.12,0.04,0.1,0.08,0.12]
  while len(cache)<budget:
    best=min(cache.values(),key=lambda r:r['J']);x=best['x'];improved=False
    for i in range(NP):
      for sgn in(1,-1):
        if len(cache)>=budget:break
        y=list(x);y[i]+=sgn*step[i]
        if f(y)<best['J']-1e-9:improved=True;break
      if improved:break
    if not improved:step=[s/2 for s in step]
    if max(s/(HI[i]-LO[i]) for i,s in enumerate(step))<0.01:break
  best=min(cache.values(),key=lambda r:r['J']);print('MELHOR',best['x'],best['kt'],round(best['J'],2),best['T'],flush=True)
