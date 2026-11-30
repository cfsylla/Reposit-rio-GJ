# Etapa 7e: por mapa e tipo de luta, % de lutas com round perdido, % sem round perdido (3:0) e % de derrotas, hoje vs candidato.
import json,glob,collections,sys
def tipo(f):
  if f.get('event'):return None
  if f.get('raid') or f.get('campaign')=='monsters':return 'raid/titã'
  if f['type']=='boss':return 'boss'
  if f.get('campaign') in('blackfang','dawncrest'):return 'ordem'
  return 'elite' if f['type']=='elite' else 'simples'
def tab(pats):
  c=collections.defaultdict(lambda:[0,0,0]);dm=collections.Counter();runs=0
  for p in pats:
    for fn in glob.glob(p):
      for l in open(fn):
        r=json.loads(l);runs+=1
        if r['result']!='victory' and r.get('deathAt'):dm[(r['deathAt']['act'])]+=1
        for f in r['fights']:
          t=tipo(f)
          if not t:continue
          k=(f['act'],t);c[k][0]+=1;c[k][1]+=any(x['r']!='win' for x in f.get('rounds',[]));c[k][2]+=f['result']!='win'
  return c,dm,runs
O='balance/out/endgame/';V='balance/out/valid/'+(sys.argv[1] if len(sys.argv)>1 else 'cand1')+'/'
for nome,hj,cd in[('Endgame (18 níveis)',[O+'e9_ref/A63N*'],[V+'E*.jsonl']),('Jogo base 3 mapas (5/10/15 nós)',[O+'e11_ref/B3hojen*'],[V+'B3n*.jsonl'])]:
  print('\n###',nome);H,dh,nh=tab(hj);C,dc,nc=tab(cd)
  print('| Mapa | Tipo | n hoje | Com round perdido hoje → cand | Derrota hoje → cand |\n|---|---|---|---|---|')
  for a in(1,2,3):
    for t in['simples','elite','ordem','raid/titã','boss']:
      h=H.get((a,t));x=C.get((a,t))
      if not h or not x:continue
      print(f'| {a} | {t} | {h[0]} | {100*h[1]/h[0]:.0f}% → {100*x[1]/x[0]:.0f}% | {100*h[2]/h[0]:.1f}% → {100*x[2]/x[0]:.1f}% |')
  print('Mortes por mapa (% das runs): hoje',{a:round(100*v/nh) for a,v in sorted(dh.items())},'cand',{a:round(100*v/nc) for a,v in sorted(dc.items())})
