# Fila da noite (02→03/12): espera a rodada 6 acabar e valida com todos os decks 3 opções, para o Carlos escolher de manhã:
#   A = melhor nota geral; B = melhor que segura o deck meta mais forte (≤ 82%); C = melhor que mantém os prontos na meta (≥ 10%)
#   todas exigindo a escada (mapa 1 < 2 < 3) em cada faixa de nível. Endgame completo: 24 prontos + 12 customs × 18 níveis × 15 seeds.
# Também roda "hoje" para os 12 customs (referência) e confere que o jogo base não muda. Retomável: pula o que já existe.
import json,os,subprocess,concurrent.futures as cf,time,shutil,sys,importlib.util
R='/home/user/Reposit-rio-GJ';os.chdir(R)
def say(*a):print(time.strftime('%H:%M'),*a,flush=True)
while not any(l.startswith('MELHOR') for l in open('balance/calibracao/otim6.out')):time.sleep(60)
a_=sys.argv;sys.argv=[a_[0]]
sp=importlib.util.spec_from_file_location('o6','balance/calibracao/otimizar6.py');o6=importlib.util.module_from_spec(sp);sp.loader.exec_module(o6)
sys.argv=a_
C=sorted(o6.cache.values(),key=lambda r:r['J'])
def lad(r):return sum(v for k,v in r['T'].items() if k.startswith('escada'))<1
pick={'A':C[0]}
for nm,ok in(('B',lambda r:r['m']['Emeta_max']<=82),('C',lambda r:r['m']['Ep']>=10)):
  c=[r for r in C if ok(r) and lad(r)];
  if c:pick[nm]=c[0]
seen=set();opts=[]
for nm,r in pick.items():
  if r['tag'] in seen:continue
  seen.add(r['tag']);opts.append((nm,r));say('opção',nm,r['tag'],r['x'],round(r['J'],1))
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
def eg(dir_,var,decks):return [(SIM+['--decks',dk,'--seeds','1-15','--tree',EL[lv][0]]+EL[lv][1],{},var,f'{dir_}/eg/E{lv:02d}_{dk}.jsonl') for lv in range(1,19) for dk in decks]
H='balance/out/r6/hoje';os.makedirs(H+'/eg',exist_ok=True);VH=os.path.abspath('balance/out/r3/variantes/hoje.json')
for dk in PRE:
  for lv in range(1,19):
    s=f'balance/out/r3b/hoje_cheia/E{lv:02d}_{dk}.jsonl';t=f'{H}/eg/E{lv:02d}_{dk}.jsonl'
    if os.path.exists(s) and not os.path.exists(t):shutil.copy(s,t)
batch(eg(H,VH,CUS),'hoje customs')
json.dump([{'opcao':nm,'tag':r['tag'],'x':r['x'],'J':r['J'],'m_amostra':{k:v for k,v in r['m'].items() if not k.startswith('E_')}} for nm,r in opts],open('balance/out/r6/opcoes.json','w'),indent=1)
for nm,r in opts:
  O=f'balance/out/r6/{nm}';os.makedirs(O+'/eg',exist_ok=True);os.makedirs(O+'/base',exist_ok=True)
  VF=os.path.abspath(f'{O}/variant.json');json.dump(o6.o5.variant(r['x']),open(VF,'w'))
  BD=['vanguard','fireline','goblin_horde']
  batch([(SIM+['--decks',dk,'--seeds','1-6','--tree','nodes10'],{'GJ_MAPS':'3'},v,f'{d}/base/B3n10_{dk}.jsonl') for d,v in((O,VF),(H,VH)) for dk in BD],'base '+nm)
  strip=lambda p:[{k:v for k,v in json.loads(l).items() if k!='ms'} for l in open(p)]
  say('jogo base identico',nm,all(strip(f'{O}/base/B3n10_{dk}.jsonl')==strip(f'{H}/base/B3n10_{dk}.jsonl') for dk in BD))
  batch(eg(O,VF,PRE+CUS),'endgame opção '+nm)
say('VALID6_DONE')
