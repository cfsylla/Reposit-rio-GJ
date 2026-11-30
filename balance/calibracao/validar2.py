# Etapa 7b (2ª rodada, um nível por tipo): valida as 3 melhores combinações do otimizador com amostra grande (o mesmo tamanho das medições de referência de hoje).
# Jogo base: 1, 2 e 3 mapas × 0/5/10/15 nós × 10 decks × 24 seeds. Endgame: 18 níveis × 10 decks × 15 seeds.
import json,os,subprocess,concurrent.futures as cf,sys
R='/home/user/Reposit-rio-GJ';os.chdir(R)
OUT='balance/out/valid2';os.makedirs(OUT,exist_ok=True)
DATA=json.load(open('balance/calibracao/modelo_dados.json'))
DECKS=sorted({l.split()[2] for l in open('balance/out/endgame/e13_m3_jobs.txt')})
BASE=[('B1n0',1,'nodes0'),('B1n5',1,'nodes5'),('B2n5',2,'nodes5'),('B2n10',2,'nodes10'),('B2n15',2,'nodes15'),('B3n5',3,'nodes5'),('B3n10',3,'nodes10'),('B3n15',3,'nodes15')]
log=[json.loads(l) for l in open('balance/calibracao/otim2_log.jsonl')]
top=[];
import sys
if len(sys.argv)>1:  # valida etiquetas escolhidas (ex.: ponto de troca), gravando a partir de cand4
  pass

for r in sorted(log,key=lambda r:r['J']):
  if all(max(abs(a-b) for a,b in zip(r['x'],t['x']))>0.02 for t in top):top.append(r)
  if len(top)==3:break
def variant(x):
  ks,re_,ro,rb,g,al=x;kt=[ks,ks*re_,ks*re_*ro,ks*re_*ro*rb]
  return {'aiTune':{'enabled':False},'challengeTune':{'globalScale':0.01},'powerModel':{'on':True,'kt':[round(v,4) for v in kt],'g':g,'alpha':al,'f50':{t:{'k':v['k'],'v':v['v']} for t,v in DATA['f50'].items()},'tree':DATA['tree']}}
def run(cmd,env):
  e=dict(os.environ);e.update(env);subprocess.run(cmd,env=e,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
if len(sys.argv)>1:
  top=[r for r in log if r['tag'] in sys.argv[1].split(',')];OFF=3
else:OFF=0
for i,t in enumerate(top):
  i+=OFF
  d=f'{OUT}/cand{i+1}';os.makedirs(d,exist_ok=True);vf=f'{d}/variant.json';json.dump(variant(t['x']),open(vf,'w'));json.dump(t,open(f'{d}/otim.json','w'))
  jobs=[]
  for l in open('balance/out/endgame/e9_jobs.txt'):
    p=l.split();f=f'{d}/E{p[0][4:]}_{p[2]}.jsonl'
    if not os.path.exists(f):jobs.append((['node','balance/sim/run.cjs','--decks',p[2],'--seeds','1-15','--tree',p[1],'--treebuy','all','--events','safe','--shop','balanced']+p[5:]+['--out',f],{'GJ_ROOT':'game_v65_teste','GJ_TREE_VARIANT':vf}))
  for g,m,tree in BASE:
    for dk in DECKS:
      f=f'{d}/{g}_{dk}.jsonl'
      if not os.path.exists(f):jobs.append((['node','balance/sim/run.cjs','--decks',dk,'--seeds','1-24','--tree',tree,'--treebuy','all','--events','safe','--shop','balanced','--out',f],{'GJ_ROOT':'game_v65_teste','GJ_MAPS':str(m),'GJ_TREE_VARIANT':vf}))
  with cf.ThreadPoolExecutor(4) as ex:list(ex.map(lambda j:run(*j),jobs))
  print('cand',i+1,t['x'],'ok',flush=True)
print('VALID_DONE',flush=True)
