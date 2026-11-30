# Etapa 7c: compara os candidatos validados com o jogo de hoje (mesmas seeds, amostra grande) e dá intervalos de 95%.
import json,glob,os,math,collections
R='/home/user/Reposit-rio-GJ';os.chdir(R)
def load(pat):
  out=[]
  for fn in glob.glob(pat):
    for l in open(fn):out.append(json.loads(l))
  return out
def w(rs):return 100*sum(r['result']=='victory' for r in rs)/len(rs) if rs else float('nan')
def ci(rs):
  n=len(rs);p=sum(r['result']=='victory' for r in rs)/n if n else 0;return 196*math.sqrt(p*(1-p)/max(1,n))
def death(rs):
  c=collections.Counter(r['deathAt']['type'] for r in rs if r['result']!='victory' and r.get('deathAt'));t=sum(c.values()) or 1
  return {k:round(100*v/t) for k,v in c.items()}
O='balance/out/endgame/'
HOJE={'B1n0':O+'e13_ref/B1iaoffn0_*','B1n5':O+'e13_ref/B1iaoffn5_*'}
for m in(2,3):
  for n in(5,10,15):HOJE[f'B{m}n{n}']=O+f'e11_ref/B{m}hojen{n}_*'
for lv in range(1,19):HOJE[f'E{lv:02d}']=O+f'e9_ref/A63N{lv:02d}_*'
cands=sorted(glob.glob('balance/out/valid2/cand*'))
res={'hoje':{}}
for k,p in HOJE.items():rs=load(p);res['hoje'][k]=(w(rs),ci(rs),len(rs))
res['hoje']['Etotal']=death(load(O+'e9_ref/A63N*'))
for c in cands:
  name=os.path.basename(c);res[name]={'x':json.load(open(c+'/otim.json'))['x']}
  for k in HOJE:rs=load(f'{c}/{k}_*.jsonl');res[name][k]=(w(rs),ci(rs),len(rs))
  res[name]['Etotal']=death(load(f'{c}/E*.jsonl'))
json.dump(res,open('balance/calibracao/valid2_resumo.json','w'),indent=1)
cols=['hoje']+[os.path.basename(c) for c in cands]
print('grupo |'+'|'.join(cols))
for k in HOJE:print(k,'|'+'|'.join(f"{res[c][k][0]:.0f}±{res[c][k][1]:.0f} (n{res[c][k][2]})" for c in cols))
for c in cols:print(c,res[c].get('x'),'mortes endgame por tipo',res[c]['Etotal'])
