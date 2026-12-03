# Valida o melhor da rodada 8 (espera o MELHOR em otim8.out) com o endgame completo:
# 24 prontos + 12 customs × 18 níveis × 15 seeds. Saída em balance/out/r6/R8 (comparar com hoje, A e R7 via analisar6.py). Retomável.
import json,os,subprocess,concurrent.futures as cf,time
R='/home/user/Reposit-rio-GJ';os.chdir(R)
def say(*a):print(time.strftime('%H:%M'),*a,flush=True)
while not any(l.startswith('MELHOR') for l in open('balance/calibracao/otim8.out')):time.sleep(60)
tag=[l for l in open('balance/calibracao/otim8.out') if l.startswith('MELHOR')][-1].split(']')[1].split()[0]
V=json.load(open(f'balance/out/otim8/{tag}/variant.json'));say('melhor',tag,V)
DF=os.path.abspath('balance/out/otim4/decks.json');CUS=[d['id'] for d in json.load(open(DF))['decks']]
PRE=[l.strip() for l in open('balance/out/rev1/decks.txt') if l.strip()]
EL={}
for l in open('balance/out/endgame/e9_jobs.txt'):
  p=l.split();EL[int(p[0][4:])]=(p[1],p[5:])
SIM=['node','balance/sim/run.cjs','--treebuy','all','--events','safe','--shop','balanced']
def run(job):
  cmd,env,var,out=job
  if os.path.exists(out):return
  e=dict(os.environ,GJ_ROOT='game_v65_teste',GJ_DECKS=DF,GJ_TREE_VARIANT=var);e.update(env)
  subprocess.run(cmd+['--out',out+'.tmp'],env=e,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  if os.path.exists(out+'.tmp'):os.rename(out+'.tmp',out)
def batch(jobs,label):
  with cf.ThreadPoolExecutor(4) as ex:list(ex.map(run,jobs))
  say('pronto:',label,len(jobs))
H='balance/out/r6/hoje';VH=os.path.abspath('balance/out/r3/variantes/hoje.json')
O='balance/out/r6/R8';os.makedirs(O+'/eg',exist_ok=True);os.makedirs(O+'/base',exist_ok=True)
VF=os.path.abspath(f'{O}/variant.json');json.dump(V,open(VF,'w'))
BD=['vanguard','fireline','goblin_horde']
batch([(SIM+['--decks',dk,'--seeds','1-6','--tree','nodes10'],{'GJ_MAPS':'3'},VF,f'{O}/base/B3n10_{dk}.jsonl') for dk in BD],'base')
strip=lambda p:[{k:v for k,v in json.loads(l).items() if k!='ms'} for l in open(p)]
say('jogo base identico',all(strip(f'{O}/base/B3n10_{dk}.jsonl')==strip(f'{H}/base/B3n10_{dk}.jsonl') for dk in BD))
batch([(SIM+['--decks',dk,'--seeds','1-15','--tree',EL[lv][0]]+EL[lv][1],{},VF,f'{O}/eg/E{lv:02d}_{dk}.jsonl') for lv in range(1,19) for dk in PRE+CUS],'endgame R8')
say('VALID8_DONE')
