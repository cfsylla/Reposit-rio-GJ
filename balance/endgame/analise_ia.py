# Análise E12/E13 (níveis de IA). Uso: python3 analise_ia.py <dir out/endgame>
import json,glob,os,sys,collections
D=sys.argv[1]
def load(pat):
  g=collections.defaultdict(list)
  for fn in glob.glob(pat):
    for l in open(fn):g[os.path.basename(fn).split('_')[0]].append(json.loads(l))
  return g
def w(R):return 100*sum(r['result']=='victory' for r in R)/len(R) if R else float('nan')
eg=load(D+'/e9_ref/A63N*.jsonl');eg.update(load(D+'/e12_ref/IAN*.jsonl'))
print('## Endgame: vitória por faixa de níveis\n\n| Níveis | IA de hoje | IA nova | Diferença |\n|---|---|---|---|')
T={'A63N':[],'IAN':[]}
for a,b in[(1,3),(4,6),(7,9),(10,12),(13,15),(16,18),(1,18)]:
  x=[r for L in range(a,b+1) for r in eg.get(f'A63N{L:02d}',[])];y=[r for L in range(a,b+1) for r in eg.get(f'IAN{L:02d}',[])]
  lab=f'{a}–{b}' if (a,b)!=(1,18) else '**Média**';print(f'| {lab} | {w(x):.0f}% | {w(y):.0f}% | {w(y)-w(x):+.0f} |')
print('\nPor nível: '+', '.join(f"{L}: {w(eg.get(f'A63N{L:02d}',[])):.0f}→{w(eg.get(f'IAN{L:02d}',[])):.0f}" for L in range(1,19)))
def where(r):
  d=r.get('deathAt')
  if not d:return None
  return f"mapa {d['act']} "+('raid' if d.get('raid') else d['type'])
allx=[r for k,R in eg.items() if k.startswith('A63N') for r in R];ally=[r for k,R in eg.items() if k.startswith('IAN') for r in R]
print('\n## Endgame: onde morre (% das runs)\n\n| Local | IA de hoje | IA nova |\n|---|---|---|')
for k in sorted({where(r) for r in allx+ally if where(r)}):print(f'| {k} | {100*sum(where(r)==k for r in allx)/len(allx):.1f}% | {100*sum(where(r)==k for r in ally)/len(ally):.1f}% |')
b=load(D+'/e11_ref/B*.jsonl');b.update(load(D+'/e13_ref/B*.jsonl'))
print('\n## Jogo base\n\n| Situação | Nós | IA de hoje | IA nova | Diferença |\n|---|---|---|---|---|')
for n in(0,5):x,y=b[f'B1iaoffn{n}'],b[f'B1iaonn{n}'];print(f'| 1 mapa: vence o boss do mapa 1 | {n} | {w(x):.0f}% | {w(y):.0f}% | {w(y)-w(x):+.0f} |')
for m,t in((2,'2 mapas: vence o boss do mapa 2'),(3,'3 mapas: vence a run')):
  for n in(5,10,15):x,y=b[f'B{m}hojen{n}'],b[f'B{m}ian{n}'];print(f'| {t} | {n} | {w(x):.0f}% | {w(y):.0f}% | {w(y)-w(x):+.0f} |')
def cat(f):
  if f.get('event'):return None
  if f['type']=='boss':return '5 Boss'
  if f.get('raid') or f['campaign']=='monsters':return None
  if f['campaign'] in('blackfang','dawncrest'):return '3 Ordem'
  if f['type']=='elite':return '2 Elite'
  return '1 Simples'
def grid(R):
  c=collections.defaultdict(lambda:[0,0,0,0])
  for r in R:
    for f in r['fights']:
      k=cat(f)
      if not k:continue
      x=c[(k,f['act'])];x[0]+=1;x[1]+=f['result']!='win';x[2]+=sum(q['r']!='win' for q in f['rounds']);x[3]+=len(f['rounds'])
  return c
for name,x,y in[('Jogo base, 3 mapas, 15 nós',b['B3hojen15'],b['B3ian15']),('Endgame, todos os níveis',allx,ally)]:
  gx,gy=grid(x),grid(y)
  print(f'\n## Escada por tipo: {name} (confronto perdido %, hoje → IA nova; entre parênteses, rodadas perdidas)\n\n| Tipo | Mapa 1 | Mapa 2 | Mapa 3 |\n|---|---|---|---|')
  for k in['1 Simples','2 Elite','3 Ordem','5 Boss']:
    cells=[]
    for a in(1,2,3):
      p,q=gx[(k,a)],gy[(k,a)]
      cells.append(f"{100*p[1]/p[0]:.1f} → {100*q[1]/q[0]:.1f} ({100*p[2]/max(1,p[3]):.0f}→{100*q[2]/max(1,q[3]):.0f})" if p[0] and q[0] else '—')
    print(f'| {k[2:]} | '+' | '.join(cells)+' |')
