# Extrai todas as lutas do Carlos dos saves (runs únicas por id), com mapa, tipo, fase da carreira e árvore no início da run.
import json,glob,collections,sys
U='/root/.claude/uploads/e4b9bebe-a910-5c72-a439-a3dd3456ad55/'
SAVES={'C1':['balance/playtests/historico/Grand_Journey_Save_2026-11-12T01-28-26-289Z.json'],
 'C3':['balance/playtests/carreira_v57_R3/save_run_ate10_2026-11-16.json'],
 'C4':sorted(glob.glob('balance/playtests/carreira_v58/*.json'))+sorted(glob.glob('balance/playtests/carreira_v64/*.json'))+[U+'27b5cb6c-Grand_Journey_Save_2026-11-23T11-33-42-794Z.json']}
def cat(e):
  b=e.get('barrier');t=e['type']
  if e.get('event'):return None
  if t=='boss':return 'titan' if b=='titan' else ('trueboss' if b=='trueBoss' else 'boss')
  if b=='raid':return 'raid'
  if b=='order':return 'ordem'
  if t=='elite':return 'elite'
  return 'simples'
rows=[]
for car,files in SAVES.items():
  runs={};purch=[]
  for f in files:
    d=json.load(open(f));p=d['profile']
    for r in p['runs']:runs[r['id']]=r
    purch=p.get('skillTree',{}).get('purchases',purch)
  R=sorted(runs.values(),key=lambda r:r['startedAt'])
  unlocked=1;won=False
  for i,r in enumerate(R):
    seeds=[x.get('seed') for x in R[:i]]
    nodes=sum(1 for q in purch if q.get('run') in seeds) if purch and 'run' in purch[0] else None
    phase='D' if won else {1:'A',2:'B',3:'C'}[unlocked]
    for e in r['encounters']:
      c=cat(e)
      if not c:continue
      rl=sum(1 for x in e.get('rounds',[]) if x.get('winner')!='player')
      rows.append(dict(car=car,run=i+1,phase=phase,nodes=nodes,unlocked=unlocked,ch=len(r.get('challenges') or []),act=e.get('act') or (3 if e['key'].startswith('a3_') else 2 if e['key'].startswith('a2_') else 1),cat=c,result=e.get('result') or ('win' if e['score'][0]>e['score'][1] else 'defeat'),score=e['score'],rlost=rl,rplayed=len(e.get('rounds',[]))))
    cw=r.get('chapterWin')
    if cw:unlocked=max(unlocked,cw.get('unlockedMap',unlocked))
    if r.get('reason')=='victory':won=True;unlocked=3
json.dump(rows,open('balance/calibracao/humano_lutas.json','w'),ensure_ascii=False)
c=collections.Counter((x['car'],x['phase']) for x in rows);print(c)
print(collections.Counter((x['car'],x['run'],x['phase'],x['nodes']) for x in rows))
