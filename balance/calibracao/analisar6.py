# Análise das opções da rodada 6 (endgame completo) contra o jogo de hoje. Uso: python3 analisar6.py A C ...
import json,os,sys,collections
R='/home/user/Reposit-rio-GJ';os.chdir(R)
PRE=[l.strip() for l in open('balance/out/rev1/decks.txt') if l.strip()]
MID=['custom1L','custom2L','custom3','custom4','custom5','custom6'];PID=['jog1','jog2','jog3','jog4','jog5','jog6L']
BANDS={'começo (1–6)':range(1,7),'meio (7–12)':range(7,13),'fim (13–18)':range(13,19)}
def load(f):return [json.loads(l) for l in open(f)] if os.path.exists(f) else []
def w(rs):return 100*sum(r['result']=='victory' for r in rs)/len(rs) if rs else float('nan')
def an(tag):
  d=f'balance/out/r6/{tag}/eg';o={}
  pl={lv:w([r for dk in PRE for r in load(f'{d}/E{lv:02d}_{dk}.jsonl')]) for lv in range(1,19)}
  o['prontos média']=sum(pl.values())/18;o['prontos pior nível']=min(pl.values());o['prontos nível']=pl
  o['jogador média']=sum(w([r for lv in range(1,19) for r in load(f'{d}/E{lv:02d}_{dk}.jsonl')]) for dk in PID)/len(PID)
  mm={dk:w([r for lv in range(1,19) for r in load(f'{d}/E{lv:02d}_{dk}.jsonl')]) for dk in MID};o['meta por deck']=mm;o['meta máx']=max(mm.values())
  for b,lvs in BANDS.items():
    c=collections.defaultdict(lambda:[0,0]);dm=collections.Counter();nd=0
    for lv in lvs:
      for dk in PRE+PID:
        for r in load(f'{d}/E{lv:02d}_{dk}.jsonl'):
          acts=set()
          for x in r['fights']:
            if x.get('event'):continue
            a=x['act'];acts.add(a);lost=x['result']!='win';tight=any(q['r']!='win' for q in x['rounds'])
            for k in('luta',x['type']):c[(k,a)][0]+=1;c[(k,a)][1]+=lost
            c[('apertada',a)][0]+=1;c[('apertada',a)][1]+=tight
          if r['result']!='victory':nd+=1;dm[max(acts) if acts else 1]+=1
    o[b]={k:[round(100*c[(k,a)][1]/max(1,c[(k,a)][0]),1) for a in(1,2,3)] for k in('luta','battle','elite','boss','apertada')}
    o[b]['morre onde']=[round(100*dm[a]/max(1,nd)) for a in(1,2,3)]
  return o
for t in sys.argv[1:]:
  o=an(t);print('=====',t)
  for k,v in o.items():
    if isinstance(v,dict) and k!='prontos nível' and k!='meta por deck':
      print(' ',k);[print('    ',kk,vv) for kk,vv in v.items()]
    elif isinstance(v,dict):print(' ',k,{kk:round(vv) for kk,vv in v.items()})
    else:print(' ',k,round(v,1))
