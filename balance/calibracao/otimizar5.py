# Rodada 5 (01/12, direção do Carlos): jogo base fica como hoje; endgame desafiador desde o mapa 1, sem o salto brusco no mapa 3.
# Alavanca nova (só endgame, ≥ 1 desafio): mapBoost=[m1,m2,m3] multiplica vida/ataque/defesa dos inimigos por mapa; gs = escala por desafio.
# Alvos (simulador, endgame corrigido com teto de árvore por nível):
#  - prontos (12 medidos + 12 interpolados): média ≥ 10% e cada nível ≥ 5% · custom de jogador 35–60% · melhor meta 70–80%;
#  - desafio espalhado (prontos + jogador): lutas apertadas (perdeu ≥ 1 rodada) no mapa 1 entre 25–35%, mapa 2 entre 30–40%,
#    mapa 2 ≥ mapa 1 e mapa 3 no máximo 10 pontos acima do mapa 2; das runs que morrem, ≥ 15% no mapa 1 e ≤ 50% no mapa 3.
import json,os,sys,collections,concurrent.futures as cf,time
R='/home/user/Reposit-rio-GJ';os.chdir(R)
sys.argv_=sys.argv;sys.argv=[sys.argv[0]]
import importlib.util
spec=importlib.util.spec_from_file_location('o4','balance/calibracao/otimizar4.py');o4=importlib.util.module_from_spec(spec);spec.loader.exec_module(o4)
sys.argv=sys.argv_
RANK,MEAS,PRE,full24,MID,PID,DF,EL=o4.RANK,o4.MEAS,o4.PRE,o4.full24,o4.MID,o4.PID,o4.DF,o4.EL
OUT='balance/out/otim5';os.makedirs(OUT,exist_ok=True)
LEVELS=[1,4,7,10,13,16];ESEEDS='1-6';CSEEDS='1-4'
SIM=['node','balance/sim/run.cjs','--treebuy','all','--events','safe','--shop','balanced']
NP=4;LO=[0.9,0.9,0.75,0.0];HI=[1.8,1.8,1.2,0.03]
def variant(x):return {'aiTune':{'enabled':False},'challengeTune':{'globalScale':round(x[3],4),'mapBoost':[round(v,3) for v in x[:3]]}}
def run(cmd,env,out):
  if os.path.exists(out):return
  e=dict(os.environ);e.update(env);subprocess.run(cmd+['--out',out+'.tmp'],env=e,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  if os.path.exists(out+'.tmp'):os.rename(out+'.tmp',out)
import subprocess
def load(f):return [json.loads(l) for l in open(f)] if os.path.exists(f) else []
def w(rs):return 100*sum(r['result']=='victory' for r in rs)/len(rs) if rs else float('nan')
def evaluate(x,tag):
  d=f'{OUT}/{tag}';os.makedirs(d,exist_ok=True);vf=os.path.abspath(f'{d}/variant.json');json.dump(variant(x),open(vf,'w'))
  env={'GJ_ROOT':'game_v65_teste','GJ_TREE_VARIANT':vf,'GJ_DECKS':DF};jobs=[]
  for lv in LEVELS:
    cap,args=EL[lv]
    for dk in PRE:jobs.append((SIM+['--decks',dk,'--seeds',ESEEDS,'--tree',cap]+args,env,f'{d}/E{lv:02d}_{dk}.jsonl'))
    for dk in MID+PID:jobs.append((SIM+['--decks',dk,'--seeds',CSEEDS,'--tree',cap]+args,env,f'{d}/E{lv:02d}_{dk}.jsonl'))
  with cf.ThreadPoolExecutor(4) as ex:list(ex.map(lambda j:run(*j),jobs))
  return metrics(d)
def metrics(d):
  m={}
  for lv in LEVELS:m[f'Ep{lv}']=full24({dk:w(load(f'{d}/E{lv:02d}_{dk}.jsonl')) for dk in PRE})
  m['Ep']=sum(m[f'Ep{lv}'] for lv in LEVELS)/len(LEVELS)
  for dk in MID+PID:m['E_'+dk]=w([r for lv in LEVELS for r in load(f'{d}/E{lv:02d}_{dk}.jsonl')])
  m['Ejog']=sum(m['E_'+k] for k in PID)/len(PID);m['Emeta_max']=max(m['E_'+k] for k in MID)
  t=collections.defaultdict(lambda:[0,0]);dm=collections.Counter();nd=0
  for lv in LEVELS:
    for dk in PRE+PID:
      for r in load(f'{d}/E{lv:02d}_{dk}.jsonl'):
        acts=set()
        for x in r['fights']:
          if x.get('event'):continue
          a=x['act'];acts.add(a);t[a][0]+=1;t[a][1]+=any(q['r']!='win' for q in x['rounds'])
        if r['result']!='victory':nd+=1;dm[max(acts) if acts else 1]+=1
  for a in(1,2,3):m[f'T{a}']=100*t[a][1]/max(1,t[a][0]);m[f'D{a}']=100*dm[a]/max(1,nd)
  return m
def gap(a,b,s):return ((a-b)/s)**2 if a>b else 0
def band(v,lo,hi,s):return gap(lo,v,s)+gap(v,hi,s)
def score(m):
  T=collections.OrderedDict()
  T['prontos']=gap(10,m['Ep'],1.5)+sum(gap(5,m[f'Ep{lv}'],1.5) for lv in LEVELS)
  T['jogador']=band(m['Ejog'],35,60,3);T['meta']=band(m['Emeta_max'],70,80,3)
  T['mapa1']=band(m['T1'],25,35,2);T['mapa2']=band(m['T2'],30,40,2);T['m2>=m1']=gap(m['T1'],m['T2'],2);T['salto3']=gap(m['T3'],m['T2']+10,2)
  T['mortes']=gap(15,m['D1'],3)+gap(m['D3'],50,3)
  return sum(T.values()),T
LOG='balance/calibracao/otim5_log.jsonl';cache={}
if os.path.exists(LOG):
  for l in open(LOG):r=json.loads(l);cache[tuple(r['x'])]=r
for r in cache.values():r['J'],r['T']=score(r['m'])
def clip(x):return [min(HI[i],max(LO[i],x[i])) for i in range(NP)]
def f(x):
  x=tuple(round(v,3) for v in clip(x))
  if x in cache:return cache[x]['J']
  tag='ev%03d'%len(cache);t0=time.time();m=evaluate(list(x),tag);J,T=score(m)
  r={'x':list(x),'J':J,'T':T,'m':m,'tag':tag,'s':round(time.time()-t0)};cache[x]=r;open(LOG,'a').write(json.dumps(r)+'\n')
  ks=['Ep','Ejog','Emeta_max','T1','T2','T3','D1','D2','D3']
  print(time.strftime('%H:%M'),tag,x,round(J,1),{k:round(v,1) for k,v in T.items() if v>0.05},{k:round(m[k]) for k in ks},r['s'],'s',flush=True);return J
if __name__=='__main__':
  budget=int(sys.argv[1]) if len(sys.argv)>1 else 30
  X0=[[1,1,1,0.01],[1.2,1.15,1.0,0.01],[1.35,1.25,0.95,0.01],[1.5,1.35,0.9,0.005]]
  for p in X0:f(p)
  step=[0.12,0.1,0.06,0.005]
  while len(cache)<budget:
    best=min(cache.values(),key=lambda r:r['J']);x=best['x'];imp=False
    for i in range(NP):
      for sg in(1,-1):
        if len(cache)>=budget:break
        y=list(x);y[i]+=sg*step[i]
        if f(y)<best['J']-1e-9:imp=True;break
      if imp:break
    if not imp:step=[s/2 for s in step]
    if max(s/(HI[i]-LO[i]) for i,s in enumerate(step))<0.01:break
  best=min(cache.values(),key=lambda r:r['J']);print('MELHOR',best['x'],round(best['J'],2),dict(best['T']),{k:round(v) for k,v in best['m'].items() if not k.startswith('E_')},flush=True)
