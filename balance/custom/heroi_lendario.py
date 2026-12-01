# Regra de herói que o Carlos está validando (01/12): herói Lendário, no máximo 1 herói por deck e 1 cópia. Sem o trait de 6 (fica para depois).
# Revisa os decks que violam a regra: custom1 (4 heróis × 4), custom2 (Shogun × 4) e jog6 (Shogun × 2).
# Aptidão = lutas vencidas por run no endgame nível 6 com o teto de árvore certo (cap875), C ajustada teto 6, seeds 1-16.
# Depois roda o endgame corrigido (18 níveis, hoje e C teto 6) dos decks revisados: custom1L, custom2L, jog6L.
import json,os,time,subprocess,concurrent.futures as cf
R='/home/user/Reposit-rio-GJ';os.chdir(R)
def say(*a):print(time.strftime('%H:%M'),*a,flush=True)
P={c['id']:c for c in json.load(open('balance/custom/pool.json'))['pool']}
C={d['id']:d for d in json.load(open('balance/custom/decks_custom.json'))['decks']}
J={d['id']:d for d in json.load(open('balance/custom/decks_jogadores.json'))['decks']}
EL={}
for l in open('balance/out/endgame/e9_jobs.txt'):
  p=l.split();EL[int(p[0][4:])]=(p[1],p[5:])
V='balance/out/r3/variantes/';OUT='balance/out/custom_lendario';os.makedirs(OUT,exist_ok=True)
def key(cnt,rel):return '_'.join(f'{k}{v}' for k,v in sorted(cnt.items()))+'_'+rel
def fit(cnt,rel):
  assert sum(cnt.values())==20 and max(cnt.values())<=4 and sum(v for k,v in cnt.items() if P[k].get('hero'))<=1
  k=key(cnt,rel);df=f'{OUT}/{k}.json';of=f'{OUT}/{k}.jsonl'
  if not os.path.exists(of):
    json.dump({'decks':[{'id':'hx','counts':cnt,'startRelic':rel}]},open(df,'w'))
    cap,args=EL[6]
    subprocess.run(['node','balance/sim/run.cjs','--decks','hx','--seeds','1-16','--tree',cap,'--treebuy','all','--events','safe','--shop','balanced']+args+['--out',of+'.tmp'],env=dict(os.environ,GJ_ROOT='game_v65_teste',GJ_DECKS=os.path.abspath(df),GJ_TREE_VARIANT=V+'cadj_t6.json'),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    os.rename(of+'.tmp',of)
  rs=[json.loads(l) for l in open(of)];return sum(r['wins'] for r in rs)/len(rs),100*sum(r['result']=='victory' for r in rs)/len(rs)
def best(cands,label):
  with cf.ThreadPoolExecutor(3) as ex:res=list(ex.map(lambda c:(c,)+fit(*c),cands))
  for c,f,wv in sorted(res,key=lambda r:-r[1])[:5]:say(label,round(f,2),round(wv),c[0],c[1])
  return max(res,key=lambda r:r[1])
fac=lambda c:P[c]['traits'][0]
# custom1: escolhe 1 dos 4 heróis; mantém feline_swordsman ×4 e completa com os 4 colegas de facção do herói de maior raridade (4,4,4,3)
d=C['custom1'];c1=[]
for h in [k for k in d['counts'] if P[k].get('hero')]:
  mates=sorted([k for k in P if not P[k].get('hero') and fac(k)==fac(h) and k!='feline_swordsman'],key=lambda k:-P[k]['rarity'])
  for keep_sw in (True,False):
    base={'feline_swordsman':4} if keep_sw else {}
    need=19-sum(base.values());cnt=dict(base);cnt[h]=1
    for m in mates:
      if need<=0:break
      n=min(4,need);cnt[m]=n;need-=n
    if need==0:c1.append((cnt,d['startRelic']))
r1=best(c1,'custom1L')
# custom2: Shogun 4→1; os 3 lugares vão para uma carta nova ×3 que divida um traço com o deck
d=C['custom2'];base={k:v for k,v in d['counts'].items() if not P[k].get('hero')};base['hero_ib_shogun']=1
tr=set(t for k in d['counts'] for t in P[k]['traits'])
c2=[]
for k in P:
  if P[k].get('hero') or k in base or not (set(P[k]['traits'])&tr):continue
  cnt=dict(base);cnt[k]=3;c2.append((cnt,d['startRelic']))
r2=best(c2,'custom2L')
# jog6: Shogun 2→1, +1 fighter (escolha de jogador, sem busca)
j6=dict(J['jog6']['counts']);j6['hero_ib_shogun']=1;j6['fighter']=4
PR=[10,15,20,25]
def cost(cnt):return sum(n*PR[P[k]['rarity']] for k,n in cnt.items() if not P[k].get('hero'))
outd=[{'id':'custom1L','tema':'Meowri/heróis revisado (1 herói Lendário)','base':'custom1','counts':r1[0][0],'startRelic':r1[0][1],'fit':r1[1],'win_nivel6':r1[2]},
{'id':'custom2L','tema':'Impulsive revisado (1 herói Lendário)','base':'custom2','counts':r2[0][0],'startRelic':r2[0][1],'fit':r2[1],'win_nivel6':r2[2]},
{'id':'jog6L','tema':'Legends of the East com 1 Shogun (jogador)','base':'jog6','counts':j6,'startRelic':J['jog6']['startRelic']}]
for o in outd:o['custo_sem_heroi']=cost(o['counts']);o['herois']=sum(v for k,v in o['counts'].items() if P[k].get('hero'))
DF='balance/custom/decks_lendario.json'
json.dump({'note':'Regra de herói em validação (01/12): Lendário, máx. 1 herói por deck, 1 cópia. Custo sem o herói (preço da Lendária a definir).','decks':outd},open(DF,'w'),indent=1,ensure_ascii=False)
say('decks revisados',[(o['id'],o['counts'],o['startRelic']) for o in outd])
jobs=[]
for tag,var in[('cadj_t6',V+'cadj_t6.json'),('hoje_cheia',V+'hoje.json')]:
  for o in outd:
    for lv in range(1,19):jobs.append((o['id'],lv,var,f'balance/out/r3b/{tag}/E{lv:02d}_{o["id"]}.jsonl'))
def run(j):
  dk,lv,var,out=j
  if os.path.exists(out):return
  cap,args=EL[lv]
  subprocess.run(['node','balance/sim/run.cjs','--decks',dk,'--seeds','1-15','--tree',cap,'--treebuy','all','--events','safe','--shop','balanced']+args+['--out',out+'.tmp'],env=dict(os.environ,GJ_ROOT='game_v65_teste',GJ_DECKS=os.path.abspath(DF),GJ_TREE_VARIANT=var),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  if os.path.exists(out+'.tmp'):os.rename(out+'.tmp',out)
with cf.ThreadPoolExecutor(3) as ex:list(ex.map(run,jobs))
say('LENDARIO_DONE',len(jobs))
