# Validação do melhor candidato da rodada 5 (mapBoost, só endgame; cópia de teste, nada vai para o jogo real).
#  - endgame corrigido (teto de árvore por nível): 24 prontos + 12 customs × 18 níveis × 15 seeds, candidato e hoje;
#  - jogo base: checagem de que nada muda (mapBoost só age com desafios ativos).
import json,os,subprocess,concurrent.futures as cf,time,shutil
R='/home/user/Reposit-rio-GJ';os.chdir(R)
def say(*a):print(time.strftime('%H:%M'),*a,flush=True)
L=[json.loads(l) for l in open('balance/calibracao/otim5_log.jsonl')];best=min(L,key=lambda r:r['J'])
tag=best['tag'];say('melhor',tag,best['x'],round(best['J'],1))
O=f'balance/out/r5/{tag}';H='balance/out/r5/hoje';
for d in(O+'/eg',O+'/base',H+'/eg',H+'/base'):os.makedirs(d,exist_ok=True)
VF=os.path.abspath(f'{O}/variant.json');shutil.copy(f'balance/out/otim5/{tag}/variant.json',VF)
VH=os.path.abspath('balance/out/r3/variantes/hoje.json')
json.dump({'tag':tag,'x':best['x'],'J':best['J']},open(f'{O}/candidato.json','w'),indent=1)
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
# jogo base: 6 prontos, mapa 3 com 10 nós, nos dois — deve sair idêntico
BD=['vanguard','fireline','goblin_horde','high_court','north','quake']
batch([(SIM+['--decks',dk,'--seeds','1-8','--tree','nodes10'],{'GJ_MAPS':'3'},v,f'{d}/base/B3n10_{dk}.jsonl') for d,v in((O,VF),(H,VH)) for dk in BD],'jogo base')
same=all(open(f'{O}/base/B3n10_{dk}.jsonl').read()==open(f'{H}/base/B3n10_{dk}.jsonl').read() for dk in BD)
say('jogo base identico:',same)
batch([(SIM+['--decks',dk,'--seeds','1-15','--tree',EL[lv][0]]+EL[lv][1],{},VH,f'{H}/eg/E{lv:02d}_{dk}.jsonl') for lv in range(1,19) for dk in CUS],'endgame hoje customs')
batch([(SIM+['--decks',dk,'--seeds','1-15','--tree',EL[lv][0]]+EL[lv][1],{},VF,f'{O}/eg/E{lv:02d}_{dk}.jsonl') for lv in range(1,19) for dk in PRE+CUS],'endgame candidato')
for dk in PRE:
  for lv in range(1,19):
    s=f'balance/out/r3b/hoje_cheia/E{lv:02d}_{dk}.jsonl';t=f'{H}/eg/E{lv:02d}_{dk}.jsonl'
    if os.path.exists(s) and not os.path.exists(t):shutil.copy(s,t)
say('VALID5_DONE')
