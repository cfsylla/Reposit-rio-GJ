# Alavanca 7 (30/11): a partir da C (cand4 da 2ª rodada), testa a suavização do boss do mapa 1 (b1 ≤ 1), tudo o mais fixo.
# Critério (regra "mapa 1 < mapa 2 < mapa 3"): % de derrota no boss do mapa 1 ≤ boss do mapa 2, com a menor suavização possível.
import json,sys,os,collections
sys.argv=['x','hoje'];src=open('balance/calibracao/otimizar2.py').read().split('B0=baseline()')[0];exec(src)
OUT='balance/out/otim_b1';os.makedirs(OUT,exist_ok=True)
C=[0.555,1.058,1.0,1.427,1.021,0.491]
v0=variant
def variant(x):
  v=v0(C);v['powerModel']['b1']=x;return v
def mapdeaths(d):
  c=collections.Counter();n=0
  for fn in glob.glob(d+'/*.jsonl'):
    for l in open(fn):
      r=json.loads(l);n+=1
      if r['result']!='victory' and r.get('deathAt'):c[r['deathAt']['act']]+=1
  return {a:round(100*c[a]/n,1) for a in(1,2,3)}
LOG='balance/calibracao/otim_b1_log.jsonl'
done={json.loads(l)['b1'] for l in open(LOG)} if os.path.exists(LOG) else set()
for b1 in [1.0,0.9,0.8,0.7,0.6]:
  if b1 in done:continue
  tag=f'b{int(b1*100)}';m=evaluate(b1,tag);m['mortes_mapa']=mapdeaths(f'{OUT}/{tag}')
  open(LOG,'a').write(json.dumps({'b1':b1,'m':m})+'\n')
  print(tag,{k:round(v) for k,v in m.items() if k[0] in 'BEM' and k!='mortes_mapa'},'boss L1/L2/L3',[round(m.get(f'L{a}_boss',0),1) for a in(1,2,3)],'mortes por mapa',m['mortes_mapa'],flush=True)
print('B1_DONE',flush=True)
