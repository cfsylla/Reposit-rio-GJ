# Endgame corrigido (teto de árvore por nível, como rodada3b) para os 6 decks custom de jogador (não meta): hoje e C ajustada teto 6.
import json,os,subprocess,concurrent.futures as cf,time
R='/home/user/Reposit-rio-GJ';os.chdir(R)
def say(*a):print(time.strftime('%H:%M'),*a,flush=True)
EL={}
for l in open('balance/out/endgame/e9_jobs.txt'):
  p=l.split();EL[int(p[0][4:])]=(p[1],p[5:])
DF=os.path.abspath('balance/custom/decks_jogadores.json');D=[d['id'] for d in json.load(open(DF))['decks']]
V='balance/out/r3/variantes/'
def run(job):
  dk,lv,var,out=job
  if os.path.exists(out):return
  cap,args=EL[lv]
  e=dict(os.environ,GJ_ROOT='game_v65_teste',GJ_DECKS=DF,GJ_TREE_VARIANT=var)
  subprocess.run(['node','balance/sim/run.cjs','--decks',dk,'--seeds','1-15','--tree',cap,'--treebuy','all','--events','safe','--shop','balanced']+args+['--out',out+'.tmp'],env=e,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  if os.path.exists(out+'.tmp'):os.rename(out+'.tmp',out)
jobs=[]
for tag,var in[('cadj_t6',V+'cadj_t6.json'),('hoje_cheia',V+'hoje.json')]:
  os.makedirs(f'balance/out/r3b/{tag}',exist_ok=True)
  jobs+=[(dk,lv,var,f'balance/out/r3b/{tag}/E{lv:02d}_{dk}.jsonl') for lv in range(1,19) for dk in D]
with cf.ThreadPoolExecutor(3) as ex:list(ex.map(run,jobs))
say('JOG_DONE',len(jobs))
