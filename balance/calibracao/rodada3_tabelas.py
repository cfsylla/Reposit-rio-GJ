# Rodada 3: gera as tabelas do relatório (markdown) a partir de balance/out/r3. Robusto a dados faltando (marca "–").
import json,glob,os,math,collections,statistics as st
R='/home/user/Reposit-rio-GJ';os.chdir(R)
O='balance/out/r3/';OE=os.environ.get('EG',O);OLD='balance/out/endgame/'
PRE=[l.strip() for l in open('balance/out/rev1/decks.txt') if l.strip()]
CUS=json.load(open('balance/custom/decks_custom.json'))['decks']
H1=json.load(open('balance/custom/decks_heroi1.json'))['decks']
TH=json.load(open('balance/calibracao/tempo_humano.json'))
VARS=[('sem','sem escala'),('t3','teto 3'),('t6','teto 6'),('t9','teto 9'),('cheia','escala cheia (hoje)')]
def load(pats):
  out=[]
  for p in ([pats] if isinstance(pats,str) else pats):
    for fn in glob.glob(p):
      for l in open(fn):
        try:out.append(json.loads(l))
        except Exception:pass
  return out
def w(rs):return 100*sum(r['result']=='victory' for r in rs)/len(rs) if rs else None
def ci(rs):
  n=len(rs);p=sum(r['result']=='victory' for r in rs)/n if n else 0;return 196*math.sqrt(p*(1-p)/max(1,n))
def f0(x):return '–' if x is None else f'{x:.0f}'
def tipo(f):
  if f.get('event'):return None
  if f.get('raid') or f.get('campaign')=='monsters':return 'raid/titã'
  if f['type']=='boss':return 'boss'
  if f.get('campaign') in('blackfang','dawncrest'):return 'ordem'
  return 'elite' if f['type']=='elite' else 'simples'
def dtipo(d):
  if d.get('raid') or d.get('campaign')=='monsters':return 'raid/titã'
  if d['type']=='boss':return 'boss'
  if d.get('campaign') in('blackfang','dawncrest'):return 'ordem'
  return 'elite' if d['type']=='elite' else 'simples'
def deaths(rs):
  c=collections.Counter(dtipo(r['deathAt']) for r in rs if r['result']!='victory' and r.get('deathAt'));t=sum(c.values()) or 1
  return {k:100*c[k]/t for k in['simples','elite','ordem','raid/titã','boss']}
def dmap(rs):
  n=len(rs) or 1;c=collections.Counter(r['deathAt']['act'] for r in rs if r['result']!='victory' and r.get('deathAt'))
  return [100*c[a]/n for a in(1,2,3)]
def eg(tag,lv,decks):return load([f'{OE}{tag}/E{lv:02d}_{d}.jsonl' for d in decks])
P=[]
def pr(*a):P.append(' '.join(str(x) for x in a))
BASE=['B1n0','B1n5','B2n5','B2n10','B2n15','B3n5','B3n10','B3n15']
BN={'B1n0':'1 mapa, 0 nós','B1n5':'1 mapa, 5 nós','B2n5':'2 mapas, 5 nós','B2n10':'2 mapas, 10 nós','B2n15':'2 mapas, 15 nós','B3n5':'3 mapas, 5 nós','B3n10':'3 mapas, 10 nós','B3n15':'3 mapas, 15 nós'}
OLDB={'B1n0':OLD+'e13_ref/B1iaoffn0_*','B1n5':OLD+'e13_ref/B1iaoffn5_*'}
for m in(2,3):
  for n in(5,10,15):OLDB[f'B{m}n{n}']=OLD+f'e11_ref/B{m}hojen{n}_*'
hb=os.path.isdir(O+'hoje/base') and len(glob.glob(O+'hoje/base/*.jsonl'))>=192
pr('## Jogo base (% de vitória, 24 decks prontos × 24 seeds = 576 runs por grupo, ±95%)\n')
pr('| Grupo | Hoje'+('' if hb else ' (medição antiga, 10 decks)')+' | C ajustada |\n|---|---|---|')
for g in BASE:
  h=load(O+f'hoje/base/{g}_*.jsonl') if hb else load(OLDB[g]);c=load(O+f'cadj/base/{g}_*.jsonl')
  pr(f'| {BN[g]} | {f0(w(h))} ±{f0(ci(h))} | {f0(w(c))} ±{f0(ci(c))} |')
hall=load(O+'hoje/base/B*.jsonl') if hb else load(list(OLDB.values()));call=load(O+'cadj/base/B*.jsonl')
pr('\nMortes por tipo no jogo base (% das mortes): hoje',{k:round(v) for k,v in deaths(hall).items()},'· C ajustada',{k:round(v) for k,v in deaths(call).items()})
# endgame por nível e variante
hh=len(glob.glob(OE+'hoje_cheia/E*.jsonl'))>=18*len(PRE)
pr('\n## Endgame: % de vitória por nível, 24 decks prontos (15 seeds = 360 runs por nível, ±5)\n')
pr('| Nível | Hoje'+('' if hh else ' (antiga, 10 decks)')+' | '+' | '.join(n for _,n in VARS)+' |\n|---|---|'+'---|'*len(VARS))
EGP={}
for lv in range(1,19):
  h=eg('hoje_cheia',lv,PRE) if hh else load(OLD+f'e9_ref/A63N{lv:02d}_*')
  row=[w(eg('cadj_'+v,lv,PRE)) for v,_ in VARS];EGP[lv]=row
  pr(f'| {lv} | {f0(w(h))} | '+' | '.join(f0(x) for x in row)+' |')
def avg(xs):xs=[x for x in xs if x is not None];return sum(xs)/len(xs) if xs else None
pr('| **Média** | – | '+' | '.join(f0(avg([EGP[l][i] for l in EGP])) for i in range(len(VARS)))+' |')
pr('| Mínimo | – | '+' | '.join(f0(min([EGP[l][i] for l in EGP if EGP[l][i] is not None],default=None)) for i in range(len(VARS)))+' |')
pr('| Níveis ≥ 20% | – | '+' | '.join(str(sum(1 for l in EGP if (EGP[l][i] or 0)>=20)) for i in range(len(VARS)))+' |')
pr('| Níveis 40–70% | – | '+' | '.join(str(sum(1 for l in EGP if 40<=(EGP[l][i] or 0)<=70)) for i in range(len(VARS)))+' |')
# por blocos de nível
pr('\n### Endgame em blocos de 3 níveis (24 decks prontos)\n')
pr('| Variante | 1–3 | 4–6 | 7–9 | 10–12 | 13–15 | 16–18 |\n|---|---|---|---|---|---|---|')
for i,(v,n) in enumerate(VARS):pr(f'| {n} | '+' | '.join(f0(avg([EGP[l][i] for l in range(b,b+3)])) for b in(1,4,7,10,13,16))+' |')
# decks custom
pr('\n## Decks custom (C ajustada): % de vitória média nos 18 níveis (15 seeds × 18 = 270 runs por deck)\n')
pr('| Deck | Tema | Heróis | Relíquia | Custo (💎) | '+' | '.join(n for _,n in VARS)+' |\n|---|---|---|---|---|'+'---|'*len(VARS))
pre_avg=[avg([EGP[l][i] for l in EGP]) for i in range(len(VARS))]
pr('| 24 prontos (média) | – | – | – | – | '+' | '.join(f0(x) for x in pre_avg)+' |')
for d in CUS+H1:
  vals=[w(load(f'{OE}cadj_{v}/E*_{d["id"]}.jsonl')) for v,_ in VARS]
  nh=sum(c for k,c in d['counts'].items() if k.startswith('hero'))
  pr(f"| {d['id']} | {d.get('tema','regra 1 herói')} | {nh} | {d['startRelic']} | {d.get('custo_diamantes','–')} | "+' | '.join(f0(x) for x in vals)+' |')
pr('\n### Decks custom por bloco de nível (escala cheia e teto 6)\n')
for v,n in [('cheia','escala cheia'),('t6','teto 6')]:
  pr(f'\n{n}:\n\n| Deck | 1–3 | 4–6 | 7–9 | 10–12 | 13–15 | 16–18 |\n|---|---|---|---|---|---|---|')
  for d in [{'id':x} for x in ['_pre']]+CUS+H1:
    ds=PRE if d['id']=='_pre' else [d['id']]
    pr(f"| {'24 prontos' if d['id']=='_pre' else d['id']} | "+' | '.join(f0(w(load([f'{OE}cadj_{v}/E{l:02d}_{x}.jsonl' for l in range(b,b+3) for x in ds]))) for b in(1,4,7,10,13,16))+' |')
# mortes no endgame
pr('\n## Onde morrem no endgame (24 decks prontos)\n')
pr('| Variante | Simples | Elite | Ordem | Raid/Titã | Boss | Mapa 1 | Mapa 2 | Mapa 3 (% das runs) |\n|---|---|---|---|---|---|---|---|---|')
srcs=[('hoje'+('' if hh else ' (antiga)'),load(OE+'hoje_cheia/E*.jsonl') if hh else load(OLD+'e9_ref/A63N*'))]+[(n,load([f'{OE}cadj_{v}/E*_{d}.jsonl' for d in PRE])) for v,n in VARS]
for n,rs in srcs:
  if not rs:continue
  if n.startswith('hoje') and hh:rs=[r for r in rs if r['deck'] in PRE]
  d=deaths(rs);m=dmap(rs)
  pr(f'| {n} | '+' | '.join(f0(d[k]) for k in['simples','elite','ordem','raid/titã','boss'])+' | '+' | '.join(f0(x) for x in m)+' |')
# lutas por mapa e tipo
def tab(rs):
  c=collections.defaultdict(lambda:[0,0,0])
  for r in rs:
    for f in r['fights']:
      t=tipo(f)
      if not t:continue
      k=(f['act'],t);c[k][0]+=1;c[k][1]+=any(x['r']!='win' for x in f.get('rounds',[]));c[k][2]+=f['result']!='win'
  return c
pr('\n## Luta a luta: % de lutas perdidas (com round perdido), endgame 24 decks prontos\n')
cols=[srcs[0]]+[s for s in srcs[1:] if s[0] in('sem escala','teto 6','escala cheia (hoje)')]
T=[(n,tab([r for r in rs if r['deck'] in PRE])) for n,rs in cols]
pr('| Mapa | Tipo | '+' | '.join(n for n,_ in T)+' |\n|---|---|'+'---|'*len(T))
for a in(1,2,3):
  for t in['simples','elite','ordem','raid/titã','boss']:
    cells=[]
    for n,c in T:
      x=c.get((a,t));cells.append('–' if not x else f'{100*x[2]/x[0]:.1f}% ({100*x[1]/x[0]:.0f}%)')
    pr(f'| {a} | {t} | '+' | '.join(cells)+' |')
pr('\nJogo base 3 mapas (5/10/15 nós), mesma tabela:\n')
bh=load(O+'hoje/base/B3n*.jsonl') if hb else load(OLD+'e11_ref/B3hojen*');bc=load(O+'cadj/base/B3n*.jsonl')
TB=[('hoje'+('' if hb else ' (antiga)'),tab(bh)),('C ajustada',tab(bc))]
pr('| Mapa | Tipo | '+' | '.join(n for n,_ in TB)+' |\n|---|---|'+'---|'*len(TB))
for a in(1,2,3):
  for t in['simples','elite','ordem','raid/titã','boss']:
    pr(f'| {a} | {t} | '+' | '.join('–' if not c.get((a,t)) else f'{100*c[(a,t)][2]/c[(a,t)][0]:.1f}% ({100*c[(a,t)][1]/c[(a,t)][0]:.0f}%)' for _,c in TB)+' |')
# diamantes no endgame
pr('\n## Diamantes no endgame (ganho de perfil por run, árvore completa)\n')
pr('| Variante | Média por run (prontos) | Vitória | Derrota | Runs para pagar um deck custom de 300–440 💎 |\n|---|---|---|---|---|')
for v,n in VARS:
  rs=load([f'{OE}cadj_{v}/E*_{d}.jsonl' for d in PRE]);
  if not rs:continue
  dd=[r['diamonds']['perfil'] for r in rs if r.get('diamonds')];vv=[r['diamonds']['perfil'] for r in rs if r.get('diamonds') and r['result']=='victory'];ll=[r['diamonds']['perfil'] for r in rs if r.get('diamonds') and r['result']!='victory']
  m=st.mean(dd) if dd else None
  pr(f'| {n} | {f0(m)} | {f0(st.mean(vv) if vv else None)} | {f0(st.mean(ll) if ll else None)} | {f0(300/m) if m else "–"}–{f0(440/m) if m else "–"} |')
# carreira
def tempo(r):
  if r['result']=='victory':return TH['vitória']['mediana']
  a=(r.get('deathAt') or {}).get('act') or r.get('act') or 1
  return TH[f'derrota mapa {min(3,a)}']['mediana']
pr('\n## Carreira: primeira vitória (24 decks × 2 carreiras, até 40 runs)\n')
pr('| Configuração | Carreiras com vitória | Run da 1ª vitória (mediana · p25–p75) | Nós na 1ª vitória (mediana) | Tempo humano estimado (mediana) | Diamantes até a 1ª vitória (mediana) |\n|---|---|---|---|---|---|')
SUB=[]
for tag,n in[('hoje','Hoje'),('cadj','C ajustada')]:
  fs=glob.glob(O+f'{tag}/carreira/*.jsonl')
  if not fs:pr(f'| {n} | ainda não medido | | | | |');continue
  car=collections.defaultdict(list)
  for r in load(O+f'{tag}/carreira/*.jsonl'):car[(r['deck'],r['career'])].append(r)
  K=[];N=[];T=[];D=[];tot=len(car)
  for k,rs in car.items():
    rs.sort(key=lambda r:r['run'])
    for i,r in enumerate(rs):
      if r['result']=='victory':
        K.append(r['run']);N.append(r['nodesBefore']);T.append(sum(tempo(x) for x in rs[:i+1]));D.append(sum((x.get('diamonds') or {}).get('perfil',0) for x in rs[:i+1]));break
  q=lambda xs,p:sorted(xs)[int(p*(len(xs)-1))] if xs else None
  pr(f'| {n} | {len(K)}/{tot} | {f0(st.median(K) if K else None)} · {f0(q(K,.25))}–{f0(q(K,.75))} | {f0(st.median(N) if N else None)} | {f0(st.median(T)/60 if T else None)} h | {f0(st.median(D) if D else None)} |')
  # tabela por faixa de runs
  SUB.append(f'\n{n}, vitória por faixa de runs:\n\n| Runs | Nós no início (média) | Vence | Diamantes por run |\n|---|---|---|---|')
  allr=[r for rs in car.values() for r in rs]
  for a in range(1,41,5):
    rr=[r for r in allr if a<=r['run']<a+5]
    if not rr:continue
    SUB.append(f"| {a}–{a+4} | {st.mean(r['nodesBefore'] for r in rr):.1f} | {f0(w(rr))}% | {st.mean((r.get('diamonds') or {}).get('perfil',0) for r in rr):.1f} |")
P.extend(SUB)
open(os.environ.get('TAB_OUT','balance/calibracao/rodada3_tabelas.md'),'w').write('\n'.join(P)+'\n');print('\n'.join(P))
