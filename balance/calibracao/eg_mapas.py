# Endgame por mapa: onde as runs morrem e quanto as lutas de cada mapa apertam (luta apertada = perdeu ao menos 1 rodada).
import json,os,sys,collections
R='/home/user/Reposit-rio-GJ';os.chdir(R)
PRE=[l.strip() for l in open('balance/out/rev1/decks.txt') if l.strip()]
MID=['custom1L','custom2L','custom3','custom4','custom5','custom6'];PID=['jog1','jog2','jog3','jog4','jog5','jog6L']
def stats(d,decks,lvs):
  n=0;win=0;death=collections.Counter();reach=collections.Counter();tight=collections.defaultdict(lambda:[0,0]);lost=collections.defaultdict(lambda:[0,0])
  for lv in lvs:
    for dk in decks:
      f=f'{d}/E{lv:02d}_{dk}.jsonl'
      if not os.path.exists(f):continue
      for l in open(f):
        r=json.loads(l);n+=1;win+=r['result']=='victory';acts=set()
        for x in r['fights']:
          if x.get('event'):continue
          a=x['act'];acts.add(a);rl=sum(1 for q in x.get('rounds',[]) if q['r']!='win')
          tight[a][0]+=1;tight[a][1]+=rl>0
          mine=sum(q.get('mine',0) for q in x.get('rounds',[]));alive=sum(q.get('alive',0) for q in x.get('rounds',[]))
          lost[a][0]+=mine;lost[a][1]+=mine-alive
        for a in acts:reach[a]+=1
        if r['result']!='victory':death[max(acts) if acts else 1]+=1
  if not n:return None
  return {'n':n,'win':100*win/n,'morre':{a:round(100*death[a]/n) for a in(1,2,3)},'apertada':{a:round(100*tight[a][1]/max(1,tight[a][0])) for a in(1,2,3)},'perde_unid':{a:round(100*lost[a][1]/max(1,lost[a][0])) for a in(1,2,3)}}
if __name__=='__main__':
  d=sys.argv[1]
  for nome,ds in[('prontos',PRE),('jogador',PID),('meta',MID)]:
    for a,b in[(1,6),(7,12),(13,18)]:
      s=stats(d,ds,range(a,b+1))
      if s:print(nome,f'{a}-{b}',round(s['win']),'morre',s['morre'],'apertada',s['apertada'],'unid perdidas',s['perde_unid'])
