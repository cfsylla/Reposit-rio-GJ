# Monta 6 decks custom fortes (regras do jogo: 20 cartas, até 4 cópias, relíquia permanente qualquer).
# Inclui as 17 cartas de herói (ultra raras, custo 4), compráveis como qualquer carta.
# Aptidão: run de endgame no nível 6 (árvore cap300), na configuração em teste (variante passada em argv[1]); nota = lutas vencidas por run (média), seeds 1-16.
# 1) candidatos por trait (5 personagens × 4 cópias); 2) relíquias testadas no melhor; 3) busca local (troca de personagem / relíquia) nos 8 melhores temas.
import json,os,sys,random,subprocess,re,concurrent.futures as cf,collections
R='/home/user/Reposit-rio-GJ';os.chdir(R)
VAR=sys.argv[1];OUT='balance/out/custom_busca';os.makedirs(OUT,exist_ok=True)
D=json.load(open('balance/custom/pool.json'));POOL={p['id']:p for p in D['pool']};RELICS=[r['id'] for r in D['relics']]
PRICE=[10,15,20,25]
src=open('game_v65_teste/dist/decks-p3.js').read();PRE=json.loads(re.search(r'const DECKS=(\[.*?\]);',src,re.S).group(1))
L6=next(l for l in open('balance/out/endgame/e9_jobs.txt') if l.startswith('A63N06 '));EXTRA=L6.split()[5:]
LOG='balance/custom/busca_log.jsonl';cache={}
if os.path.exists(LOG):
  for l in open(LOG):r=json.loads(l);cache[r['key']]=r
def key(c,rel):return rel+'|'+','.join(sorted(c))
def evaluate(batch):
  todo=[(c,rel) for c,rel in batch if key(c,rel) not in cache]
  def one(cr):
    c,rel=cr;k=key(c,rel);h=abs(hash(k))%10**9;df=f'{OUT}/d{h}.json';of=f'{OUT}/r{h}.jsonl'
    json.dump({'decks':[{'id':'cx','counts':{t:4 for t in c},'startRelic':rel}]},open(df,'w'))
    e=dict(os.environ,GJ_ROOT='game_v65_teste',GJ_DECKS=df,GJ_TREE_VARIANT=VAR)
    subprocess.run(['node','balance/sim/run.cjs','--decks','cx','--seeds','1-16','--tree','cap300','--treebuy','all','--events','safe','--shop','balanced']+EXTRA+['--out',of],env=e,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    rs=[json.loads(l) for l in open(of)] if os.path.exists(of) else []
    return k,c,rel,(sum(r['wins'] for r in rs)/len(rs) if rs else 0),(100*sum(r['result']=='victory' for r in rs)/len(rs) if rs else 0)
  with cf.ThreadPoolExecutor(4) as ex:
    for k,c,rel,fit,wr in ex.map(one,todo):
      r={'key':k,'cards':sorted(c),'relic':rel,'fit':fit,'win':wr};cache[k]=r;open(LOG,'a').write(json.dumps(r)+'\n')
  return [cache[key(c,rel)] for c,rel in batch]
def relic_for(c):
  best=max(PRE,key=lambda d:len(set(d['counts'])&set(c)));return best['startRelic']
rnd=random.Random(5);fac=collections.defaultdict(list)
for p in D['pool']:
  for t in p['traits']:fac[t].append(p['id'])
FACTIONS=[t for t,v in fac.items() if len(v)<=10]  # facções (atributos e temperamentos têm 11+ membros, 14+ com heróis)
cands=[]
for t in FACTIONS:
  m=fac[t]
  for _ in range(3 if len(m)>5 else 1):
    c=rnd.sample(m,5) if len(m)>=5 else m+rnd.sample([x for x in POOL if x not in m and set(POOL[x]['traits'])&set(POOL[m[0]]['traits'])-{t}] or [x for x in POOL if x not in m],5-len(m))
    cands.append((tuple(sorted(c)),t))
for t in[t for t,v in fac.items() if len(v)>10]:
  c=rnd.sample(fac[t],5);cands.append((tuple(sorted(c)),t))
HEROES=[x for x in POOL if POOL[x].get('hero')]
for _ in range(4):cands.append((tuple(sorted(rnd.sample(HEROES,5))),'heróis'))
cands=list(dict.fromkeys(cands))
res=evaluate([(list(c),relic_for(c)) for c,_ in cands])
theme={key(list(c),relic_for(c)):t for c,t in cands}
print('etapa 1:',len(res),'candidatos',flush=True)
for r in sorted(res,key=lambda r:-r['fit'])[:12]:print(round(r['fit'],2),round(r['win']),r['cards'],r['relic'],flush=True)
top=max(res,key=lambda r:r['fit'])
rr=evaluate([(top['cards'],rel) for rel in RELICS]);REL8=[r['relic'] for r in sorted(rr,key=lambda r:-r['fit'])[:8]]
print('relíquias (top 8):',REL8,flush=True)
# Pedido do Carlos: 2 decks COM herói e 4 SEM herói, de temas diferentes.
def hashero(cards):return any(POOL[c].get('hero') for c in cards)
def seeds_for(rows,n):
  seen=set();out=[]
  for r in sorted(rows,key=lambda r:-r['fit']):
    t=theme.get(r['key'],'?')
    if t in seen:continue
    seen.add(t);out.append((r,t))
    if len(out)==n:break
  return out
def climb(r,t,allow_hero):
  cur=dict(r)
  for it in range(16):
    c=list(cur['cards']);rel=cur['relic']
    if it%4==3:rel=rnd.choice([x for x in REL8 if x!=rel])
    else:
      i=rnd.randrange(5);ok=[x for x in POOL if x not in c and (allow_hero or not POOL[x].get('hero'))]
      shared=[x for x in ok if len(set(POOL[x]['traits'])&set().union(*[POOL[y]['traits'] for y in c]))>=2]
      c[i]=rnd.choice(shared or ok)
    nb=evaluate([(c,rel)])[0]
    if nb['fit']>cur['fit'] and (allow_hero or not hashero(nb['cards'])):cur=nb
  cur=dict(cur);cur['tema']=t;print('tema',t,'herói' if allow_hero else 'sem herói',round(cur['fit'],2),round(cur['win']),cur['cards'],cur['relic'],flush=True);return cur
# decks sem herói: candidatos sem herói, tirando os heróis dos candidatos por facção quando preciso
nores=[r for r in res if not hashero(r['cards'])]
for r in [r for r in res if hashero(r['cards']) and theme.get(r['key'])!='heróis']:
  c=[x for x in r['cards'] if not POOL[x].get('hero')];t=theme.get(r['key'])
  while len(c)<5:c.append(rnd.choice([x for x in POOL if x not in c and not POOL[x].get('hero') and t in POOL[x]['traits']] or [x for x in POOL if x not in c and not POOL[x].get('hero')]))
  nr=evaluate([(c,r['relic'])])[0];theme[nr['key']]=t;nores.append(nr)
H=[climb(r,t,True) for r,t in seeds_for([r for r in res if hashero(r['cards'])],4)]
N=[climb(r,t,False) for r,t in seeds_for(nores,7)]
def pick(rows,n):
  seen=set();out=[]
  for r in sorted(rows,key=lambda r:-r['fit']):
    if r['tema'] in seen:continue
    seen.add(r['tema']);out.append(r)
    if len(out)==n:break
  return out
final=pick([r for r in H if hashero(r['cards'])],2)+pick(N,4)
out={'note':'6 decks custom (busca no simulador, 30/11): 2 com herói e 4 sem. counts = 4 cópias de cada.','decks':[]}
for i,r in enumerate(final):
  cost=sum(4*PRICE[POOL[c]['rarity']] for c in r['cards'])
  out['decks'].append({'id':f'custom{i+1}','tema':r['tema'],'counts':{c:4 for c in r['cards']},'startRelic':r['relic'],'fit':r['fit'],'win_nivel6':r['win'],'custo_diamantes':cost,'herois':sum(1 for c in r['cards'] if POOL[c].get('hero'))})
json.dump(out,open('balance/custom/decks_custom.json','w'),indent=1)
print('DECKS_DONE',flush=True)
