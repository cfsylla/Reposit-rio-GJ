# Rodada 3 (OK do Carlos, 30/11): C + alavanca 7 (boss do mapa 1), decks custom, escala por desafio com teto, 24 decks prontos, carreira.
# Escolha da alavanca 7: o maior b1 (menor suavização) em que a % de derrota no boss do mapa 1 fica ≤ à do boss do mapa 2.
import json,os,subprocess,concurrent.futures as cf,time
R='/home/user/Reposit-rio-GJ';os.chdir(R)
def say(*a):print(time.strftime('%H:%M'),*a,flush=True)
while not any('B1_DONE' in l for l in open('balance/calibracao/otim_b1.out')):time.sleep(60)
B=[json.loads(l) for l in open('balance/calibracao/otim_b1_log.jsonl')]
ok=[b for b in B if b['m'].get('L1_boss',0)<=b['m'].get('L2_boss',0)]
b1=max(ok,key=lambda b:b['b1'])['b1'] if ok else min(B,key=lambda b:b['b1'])['b1']
say('alavanca 7 escolhida: b1 =',b1)
DATA=json.load(open('balance/calibracao/modelo_dados.json'))
C=[0.555,1.058,1.0,1.427,1.021,0.491];ks,re_,ro,rb,g,al=C
PM={'on':True,'kt':[round(v,4) for v in [ks,ks*re_,ks*re_*ro,ks*re_*ro*rb]],'g':g,'alpha':al,'b1':b1,'f50':{t:{'k':v['k'],'v':v['v']} for t,v in DATA['f50'].items()},'tree':DATA['tree']}
V='balance/out/r3/variantes';os.makedirs(V,exist_ok=True)
CAPS=[('sem',0),('t3',3),('t6',6),('t9',9),('cheia',None)]
def vf(name,pm,cap):
  ct={'globalScale':0.01} if cap!=0 else {'globalScale':0}
  if cap:ct['globalCap']=cap
  v={'aiTune':{'enabled':False},'challengeTune':ct};
  if pm:v['powerModel']=pm
  f=f'{V}/{name}.json';json.dump(v,open(f,'w'));return f
VH=vf('hoje',None,None);VC=vf('cadj',PM,None)
# 1) decks custom (aptidão medida na C ajustada)
if not os.path.exists('balance/custom/decks_custom.json'):
  subprocess.run(['python3','balance/custom/busca_decks.py',VC],stdout=open('balance/custom/busca.out','a'),stderr=subprocess.STDOUT)
say('decks custom prontos')
PRE=[l.strip() for l in open('balance/out/rev1/decks.txt') if l.strip()]
CUS=[d['id'] for d in json.load(open('balance/custom/decks_custom.json'))['decks']];DF=os.path.abspath('balance/custom/decks_custom.json')
BASE=[('B1n0',1,'nodes0'),('B1n5',1,'nodes5'),('B2n5',2,'nodes5'),('B2n10',2,'nodes10'),('B2n15',2,'nodes15'),('B3n5',3,'nodes5'),('B3n10',3,'nodes10'),('B3n15',3,'nodes15')]
EL={}
for l in open('balance/out/endgame/e9_jobs.txt'):
  p=l.split();EL[int(p[0][4:])]=p[5:]
def run(job):
  cmd,env,out=job
  if os.path.exists(out):return
  e=dict(os.environ,GJ_ROOT='game_v65_teste',GJ_DECKS=DF);e.update(env)
  subprocess.run(cmd+['--out',out+'.tmp'],env=e,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  if os.path.exists(out+'.tmp'):os.rename(out+'.tmp',out)
def batch(jobs,label):
  with cf.ThreadPoolExecutor(4) as ex:list(ex.map(run,jobs))
  say('pronto:',label,len(jobs),'jobs')
def base_jobs(tag,var):
  d=f'balance/out/r3/{tag}/base';os.makedirs(d,exist_ok=True)
  return [(['node','balance/sim/run.cjs','--decks',dk,'--seeds','1-24','--tree',tree,'--treebuy','all','--events','safe','--shop','balanced'],{'GJ_MAPS':str(m),'GJ_TREE_VARIANT':var},f'{d}/{gname}_{dk}.jsonl') for gname,m,tree in BASE for dk in PRE]
def eg_jobs(tag,var,decks):
  d=f'balance/out/r3/{tag}';os.makedirs(d,exist_ok=True)
  return [(['node','balance/sim/run.cjs','--decks',dk,'--seeds','1-15','--tree','cap300','--treebuy','all','--events','safe','--shop','balanced']+EL[lv],{'GJ_TREE_VARIANT':var},f'{d}/E{lv:02d}_{dk}.jsonl') for lv in range(1,19) for dk in decks]
def career_jobs(tag,var):
  d=f'balance/out/r3/{tag}/carreira';os.makedirs(d,exist_ok=True)
  return [(['node','balance/sim/career.cjs','--decks',dk,'--careers','1-2','--runs','40'],{'GJ_TREE_VARIANT':var},f'{d}/{dk}.jsonl') for dk in PRE]
batch(base_jobs('cadj',VC),'C ajustada, jogo base')
for name,cap in CAPS:
  batch(eg_jobs('cadj_'+name,vf('cadj_'+name,PM,cap),PRE+CUS),'C ajustada, endgame escala '+name)
batch(career_jobs('cadj',VC),'C ajustada, carreira')
batch(base_jobs('hoje',VH),'hoje, jogo base')
batch(career_jobs('hoje',VH),'hoje, carreira')
batch(eg_jobs('hoje_cheia',VH,PRE+CUS),'hoje, endgame')
say('R3_DONE')
