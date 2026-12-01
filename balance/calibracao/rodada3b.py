# Rodada 3b (01/12): refaz o endgame da rodada 3 com o teto de árvore por nível do método e9 (cap300 no nível 1 → árvore cheia do 14 em diante).
# A rodada 3 usou cap300 em todos os níveis por erro. Saída: balance/out/r3b/<tag>/E<nn>_<deck>.jsonl. Ordem: hoje (confere com o e9), teto 6, cheia, sem, teto 9, teto 3, decks de 1 herói.
import json,os,subprocess,concurrent.futures as cf,time
R='/home/user/Reposit-rio-GJ';os.chdir(R)
def say(*a):print(time.strftime('%H:%M'),*a,flush=True)
EL={}
for l in open('balance/out/endgame/e9_jobs.txt'):
  p=l.split();EL[int(p[0][4:])]=(p[1],p[5:])
PRE=[l.strip() for l in open('balance/out/rev1/decks.txt') if l.strip()]
CUS=json.load(open('balance/custom/decks_custom.json'))['decks'];H1=json.load(open('balance/custom/decks_heroi1.json'))['decks']
ALL={'decks':CUS+H1};DF=os.path.abspath('balance/out/r3/variantes/decks_todos.json');json.dump(ALL,open(DF,'w'))
V='balance/out/r3/variantes/'
def run(job):
  dk,lv,var,out=job
  if os.path.exists(out):return
  cap,args=EL[lv]
  e=dict(os.environ,GJ_ROOT='game_v65_teste',GJ_DECKS=DF,GJ_TREE_VARIANT=var)
  subprocess.run(['node','balance/sim/run.cjs','--decks',dk,'--seeds','1-15','--tree',cap,'--treebuy','all','--events','safe','--shop','balanced']+args+['--out',out+'.tmp'],env=e,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  if os.path.exists(out+'.tmp'):os.rename(out+'.tmp',out)
def batch(tag,var,decks):
  d=f'balance/out/r3b/{tag}';os.makedirs(d,exist_ok=True)
  jobs=[(dk,lv,var,f'{d}/E{lv:02d}_{dk}.jsonl') for lv in range(1,19) for dk in decks]
  with cf.ThreadPoolExecutor(4) as ex:list(ex.map(run,jobs))
  say('pronto:',tag,len(jobs),'jobs')
C=[d['id'] for d in CUS];H=[d['id'] for d in H1]
batch('hoje_cheia',V+'hoje.json',PRE+C)
for v in['t6','cheia','sem','t9','t3']:batch('cadj_'+v,V+f'cadj_{v}.json',PRE+C)
for v in['t6','cheia','sem','t9','t3']:batch('cadj_'+v,V+f'cadj_{v}.json',H)
say('R3B_DONE')
