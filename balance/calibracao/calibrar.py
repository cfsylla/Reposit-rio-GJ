# Calibração simulador x Carlos: para cada luta real, o que o simulador faz na mesma célula (fase, árvore, mapa, tipo).
import json,glob,collections,math
H=[x for x in json.load(open('balance/calibracao/humano_lutas.json')) if x['car']!='C1']
O='balance/out/endgame/'
def simcat(f):
  if f.get('event'):return None
  if f['type']=='boss':return 'titan' if f['campaign']=='monsters' else 'boss'
  if f.get('raid') or f['campaign']=='monsters':return 'raid'
  if f['campaign'] in('blackfang','dawncrest'):return 'ordem'
  if f['type']=='elite':return 'elite'
  return 'simples'
def load(pats):
  C=collections.defaultdict(lambda:[0,0,0,0,0])  # n, perdidas, rodadas perdidas, rodadas jogadas, 3x0
  for p in pats:
    for fn in glob.glob(O+p):
      for l in open(fn):
        for f in json.loads(l)['fights']:
          c=simcat(f)
          if not c:continue
          x=C[(f['act'],c)];rl=sum(r['r']!='win' for r in f['rounds'])
          x[0]+=1;x[1]+=f['result']!='win';x[2]+=rl;x[3]+=len(f['rounds']);x[4]+=(rl==0)
  return C
SIM={('A',0):load(['e13_ref/B1iaoffn0_*']),('A',5):load(['e13_ref/B1iaoffn5_*']),
 ('B',5):load(['e11_ref/B2hojen5_*']),('B',10):load(['e11_ref/B2hojen10_*']),('B',15):load(['e11_ref/B2hojen15_*']),
 ('C',5):load(['e11_ref/B3hojen5_*']),('C',10):load(['e11_ref/B3hojen10_*']),('C',15):load(['e11_ref/B3hojen15_*']),
 ('D',21):load(['e9_ref/A63N01_*'])}
def bucket(ph,n):
  opts=[k for (p,k) in SIM if p==ph];return (ph,min(opts,key=lambda k:abs(k-(n or 0))))
agg=collections.defaultdict(lambda:collections.Counter())
for h in H:
  if h['cat'] in('trueboss',):continue
  C=SIM[bucket(h['phase'],h['nodes'])];s=C.get((h['act'],h['cat']))
  if not s or s[0]<30:
    s=[sum(C2[(h['act'],h['cat'])][i] for C2 in SIM.values() if (h['act'],h['cat']) in C2) for i in range(5)]
  if not s[0]:continue
  for key in [(h['cat'],h['act']),('TOTAL',h['phase']),('TOTAL','todas')]:
    a=agg[key];a['n']+=1;a['loss_h']+=h['result']!='win';a['loss_s']+=s[1]/s[0]
    a['rl_h']+=h['rlost'];a['rp_h']+=h['rplayed'];a['rl_s']+=s[2]/s[0];a['rp_s']+=s[3]/s[0]
    a['f_h']+=(h['rlost']==0 and h['result']=='win');a['f_s']+=s[4]/s[0]
order=[(c,a) for c in['simples','elite','ordem','raid','boss','titan'] for a in(1,2,3)]+[('TOTAL',p) for p in 'ABCD']+[('TOTAL','todas')]
print('| Célula | Lutas do Carlos | Derrotas: Carlos / simulador esperado | Rodadas perdidas: Carlos / simulador | 3×0 (ou sem perder rodada): Carlos / simulador |')
print('|---|---|---|---|---|')
for k in order:
  a=agg.get(k)
  if not a:continue
  print(f"| {k[0]} {k[1]} | {a['n']} | {a['loss_h']:.0f} / {a['loss_s']:.1f} | {100*a['rl_h']/max(1,a['rp_h']):.0f}% / {100*a['rl_s']/max(1,a['rp_s']):.0f}% | {100*a['f_h']/a['n']:.0f}% / {100*a['f_s']/a['n']:.0f}% |")
