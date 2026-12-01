# Duração real das runs do Carlos (saves de playtest): minutos entre início e fim, pelo mapa onde a run terminou.
# Runs com mais de 90 min foram excluídas (pausas: jogo aberto parado). Saída: mediana por mapa → usada para estimar o tempo até a 1ª vitória.
import json,glob,datetime,statistics,collections
seen={}
for f in sorted(glob.glob('balance/playtests/**/*.json',recursive=True)):
  try:d=json.load(open(f))
  except Exception:continue
  p=d.get('profile') if isinstance(d,dict) else None
  if not p or 'runs' not in p:continue
  for r in p['runs']:
    if r.get('id'):seen[r['id']]=r
T=lambda s:datetime.datetime.fromisoformat(s.replace('Z','+00:00'))
g=collections.defaultdict(list)
for r in seen.values():
  if not r.get('startedAt') or not r.get('endedAt'):continue
  m=(T(r['endedAt'])-T(r['startedAt'])).total_seconds()/60
  if m>90 or m<2:continue
  act=max([e.get('act',1) or 1 for e in r.get('encounters',[])]+[1]);win=r.get('reason')=='victory'
  g['vitória' if win else f'derrota mapa {act}'].append(m)
out={k:{'n':len(v),'mediana':round(statistics.median(v),1),'min':round(min(v),1),'max':round(max(v),1)} for k,v in sorted(g.items())}
json.dump(out,open('balance/calibracao/tempo_humano.json','w'),indent=1);print(out)
