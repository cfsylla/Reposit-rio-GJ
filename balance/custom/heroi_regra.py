# Regra nova de herói (ideia do Carlos, 01/12, em espera): Lendário, 1 cópia, no máximo 1 herói por deck. SEM o trait de 6 personagens (ainda não desenhado).
# Monta 2 decks: pega os decks custom SEM herói cujo tema tem herói da facção, tira 1 cópia de um personagem (4→3) e põe o herói ×1.
# Escolhe qual personagem perde a cópia pela mesma aptidão da busca (endgame nível 6, 16 seeds). Depois valida no endgame (18 níveis, 5 variantes de escala).
import json,os,sys,time,subprocess,concurrent.futures as cf
R='/home/user/Reposit-rio-GJ';os.chdir(R)
def say(*a):print(time.strftime('%H:%M'),*a,flush=True)
while not os.path.exists('balance/custom/decks_custom.json'):time.sleep(60)
D=json.load(open('balance/custom/pool.json'));POOL={p['id']:p for p in D['pool']}
C=json.load(open('balance/custom/decks_custom.json'))['decks']
L6=next(l for l in open('balance/out/endgame/e9_jobs.txt') if l.startswith('A63N06 '));EXTRA=L6.split()[5:]
VC='balance/out/r3/variantes/cadj.json';OUT='balance/out/custom_heroi1';os.makedirs(OUT,exist_ok=True)
def fit(counts,rel,tag):
  df=f'{OUT}/{tag}.json';of=f'{OUT}/{tag}.jsonl'
  json.dump({'decks':[{'id':'hx','counts':counts,'startRelic':rel}]},open(df,'w'))
  if not os.path.exists(of):
    subprocess.run(['node','balance/sim/run.cjs','--decks','hx','--seeds','1-16','--tree','cap300','--treebuy','all','--events','safe','--shop','balanced']+EXTRA+['--out',of],env=dict(os.environ,GJ_ROOT='game_v65_teste',GJ_DECKS=df,GJ_TREE_VARIANT=VC),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  rs=[json.loads(l) for l in open(of)];return sum(r['wins'] for r in rs)/len(rs)
out=[]
for d in [d for d in C if not d['herois']]:
  fac=set.intersection(*[set(POOL[c]['traits']) for c in d['counts']]) if d['counts'] else set()
  heroes=[h for h in POOL if POOL[h].get('hero') and (set(POOL[h]['traits'])&(fac or {d['tema']}))]
  if not heroes:heroes=[h for h in POOL if POOL[h].get('hero') and d['tema'] in POOL[h]['traits']]
  if not heroes:continue
  h=heroes[0];best=None
  def opt(c):
    cnt=dict(d['counts']);cnt[c]-=1;cnt[h]=1;return cnt,fit(cnt,d['startRelic'],f"{d['id']}_{c}")
  with cf.ThreadPoolExecutor(4) as ex:res=list(ex.map(lambda c:(c,)+opt(c),list(d['counts'])))
  c,cnt,f=max(res,key=lambda r:r[2])
  out.append({'id':d['id']+'_h1','tema':d['tema'],'base':d['id'],'heroi':h,'counts':cnt,'startRelic':d['startRelic'],'fit':f,'fit_sem_heroi':d['fit']})
  say(d['id'],'+',h,'(tira 1 de',c,') aptidão',round(f,2),'sem herói',round(d['fit'],2))
  if len(out)==2:break
json.dump({'note':'Regra nova de herói (em espera): 1 cópia, 1 herói por deck, sem trait de 6.','decks':out},open('balance/custom/decks_heroi1.json','w'),indent=1)
while not any(('R3_DONE' in l or 'C ajustada, carreira' in l) for l in open('balance/calibracao/rodada3.out')):time.sleep(120)
EL={};
for l in open('balance/out/endgame/e9_jobs.txt'):p=l.split();EL[int(p[0][4:])]=p[5:]
DF=os.path.abspath('balance/custom/decks_heroi1.json');jobs=[]
for name in['sem','t3','t6','t9','cheia']:
  var=f'balance/out/r3/variantes/cadj_{name}.json';d=f'balance/out/r3/cadj_{name}';os.makedirs(d,exist_ok=True)
  for dk in [x['id'] for x in out]:
    for lv in range(1,19):jobs.append((dk,lv,var,f'{d}/E{lv:02d}_{dk}.jsonl'))
def run(j):
  dk,lv,var,f=j
  if os.path.exists(f):return
  subprocess.run(['node','balance/sim/run.cjs','--decks',dk,'--seeds','1-15','--tree','cap300','--treebuy','all','--events','safe','--shop','balanced']+EL[lv]+['--out',f+'.tmp'],env=dict(os.environ,GJ_ROOT='game_v65_teste',GJ_DECKS=DF,GJ_TREE_VARIANT=var),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  if os.path.exists(f+'.tmp'):os.rename(f+'.tmp',f)
with cf.ThreadPoolExecutor(4) as ex:list(ex.map(run,jobs))
say('HEROI1_DONE')
