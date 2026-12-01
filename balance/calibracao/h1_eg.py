# Endgame corrigido (teto de árvore por nível) de custom3_h1 e custom4_h1 (= custom3/4 com 1 herói × 1), hoje e C teto 6, para comparar com custom3/4 sem herói.
import json,os,subprocess,concurrent.futures as cf,time
os.chdir('/home/user/Reposit-rio-GJ')
EL={}
for l in open('balance/out/endgame/e9_jobs.txt'):
  p=l.split();EL[int(p[0][4:])]=(p[1],p[5:])
DF=os.path.abspath('balance/custom/decks_heroi1.json');V='balance/out/r3/variantes/'
jobs=[(dk,lv,V+v,f'balance/out/r3b/{t}/E{lv:02d}_{dk}.jsonl') for t,v in[('cadj_t6','cadj_t6.json'),('hoje_cheia','hoje.json')] for lv in range(1,19) for dk in['custom3_h1','custom4_h1']]
def run(j):
  dk,lv,var,out=j
  if os.path.exists(out):return
  cap,args=EL[lv]
  subprocess.run(['node','balance/sim/run.cjs','--decks',dk,'--seeds','1-15','--tree',cap,'--treebuy','all','--events','safe','--shop','balanced']+args+['--out',out+'.tmp'],env=dict(os.environ,GJ_ROOT='game_v65_teste',GJ_DECKS=DF,GJ_TREE_VARIANT=var),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  if os.path.exists(out+'.tmp'):os.rename(out+'.tmp',out)
with cf.ThreadPoolExecutor(2) as ex:list(ex.map(run,jobs))
print(time.strftime('%H:%M'),'H1_DONE',len(jobs),flush=True)
