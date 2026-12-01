# Validação do melhor candidato da rodada 4 (só medição, nada vai para o jogo real).
# Espera MELHOR em otim4.out; mede o candidato com o mesmo método da rodada 3:
#  - jogo base: 24 prontos × 8 grupos (mapas 1–3, 0–15 nós) × 24 seeds;
#  - endgame corrigido (teto de árvore por nível, escala cheia): 24 prontos + 12 customs válidos × 18 níveis × 15 seeds;
#  - carreira: 24 prontos × 2 carreiras × até 40 runs.
import json,os,subprocess,concurrent.futures as cf,time,shutil
R='/home/user/Reposit-rio-GJ';os.chdir(R)
def say(*a):print(time.strftime('%H:%M'),*a,flush=True)
while not any(l.startswith('MELHOR') for l in open('balance/calibracao/otim4.out')):time.sleep(60)
L=[json.loads(l) for l in open('balance/calibracao/otim4_log.jsonl')];best=min(L,key=lambda r:r['J'])
tag=best['tag'];say('melhor',tag,best['x'],round(best['J'],1))
O=f'balance/out/r4/{tag}';os.makedirs(O,exist_ok=True)
VF=os.path.abspath(f'{O}/variant.json');shutil.copy(f'balance/out/otim4/{tag}/variant.json',VF)
json.dump({'tag':tag,'x':best['x'],'kt':best['kt'],'J':best['J']},open(f'{O}/candidato.json','w'),indent=1)
DF=os.path.abspath('balance/out/otim4/decks.json');CUS=[d['id'] for d in json.load(open(DF))['decks']]
PRE=[l.strip() for l in open('balance/out/rev1/decks.txt') if l.strip()]
EL={}
for l in open('balance/out/endgame/e9_jobs.txt'):
  p=l.split();EL[int(p[0][4:])]=(p[1],p[5:])
BASE=[('B1n0',1,'nodes0'),('B1n5',1,'nodes5'),('B2n5',2,'nodes5'),('B2n10',2,'nodes10'),('B2n15',2,'nodes15'),('B3n5',3,'nodes5'),('B3n10',3,'nodes10'),('B3n15',3,'nodes15')]
SIM=['node','balance/sim/run.cjs','--treebuy','all','--events','safe','--shop','balanced']
def run(job):
  cmd,env,out=job
  if os.path.exists(out):return
  e=dict(os.environ,GJ_ROOT='game_v65_teste',GJ_DECKS=DF,GJ_TREE_VARIANT=VF);e.update(env)
  subprocess.run(cmd+['--out',out+'.tmp'],env=e,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  if os.path.exists(out+'.tmp'):os.rename(out+'.tmp',out)
def batch(jobs,label):
  with cf.ThreadPoolExecutor(4) as ex:list(ex.map(run,jobs))
  say('pronto:',label,len(jobs))
for s in('base','eg','carreira'):os.makedirs(f'{O}/{s}',exist_ok=True)
batch([(SIM+['--decks',dk,'--seeds','1-24','--tree',tree],{'GJ_MAPS':str(m)},f'{O}/base/{g}_{dk}.jsonl') for g,m,tree in BASE for dk in PRE],'jogo base')
batch([(SIM+['--decks',dk,'--seeds','1-15','--tree',EL[lv][0]]+EL[lv][1],{},f'{O}/eg/E{lv:02d}_{dk}.jsonl') for lv in range(1,19) for dk in PRE+CUS],'endgame')
batch([(['node','balance/sim/career.cjs','--decks',dk,'--careers','1-2','--runs','40'],{},f'{O}/carreira/{dk}.jsonl') for dk in PRE],'carreira')
say('VALID4_DONE')
