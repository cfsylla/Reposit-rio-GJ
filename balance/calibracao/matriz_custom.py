# Matriz deck custom × deck pronto no endgame corrigido (balance/out/r3b): quanto cada custom vence a mais que cada pronto.
# Gera balance/calibracao/matriz_custom.pdf (+ .md). Uso: python3 matriz_custom.py
import json,glob,re,os
from reportlab.lib.pagesizes import A4,landscape
from reportlab.platypus import KeepTogether,SimpleDocTemplate,Table,TableStyle,Paragraph,Spacer,PageBreak
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
R='/home/user/Reposit-rio-GJ';os.chdir(R)
O='balance/out/r3b/'
PRE=[l.strip() for l in open('balance/out/rev1/decks.txt') if l.strip()]
_C={d['id']:d for d in json.load(open('balance/custom/decks_custom.json'))['decks']}
_L={d['id']:d for d in json.load(open('balance/custom/decks_lendario.json'))['decks']}
_J={d['id']:d for d in json.load(open('balance/custom/decks_jogadores.json'))['decks']}
# Só decks válidos pela regra do herói em validação (Lendário, máx. 1 herói, 1 cópia)
META=[_L['custom1L'],_L['custom2L']]+[_C[k] for k in['custom3','custom4','custom5','custom6']]
JOG=[_J[k] for k in['jog1','jog2','jog3','jog4','jog5']]+[_L['jog6L']]
for d in META+JOG:
  if 'custo_diamantes' not in d:d['custo_diamantes']=d.get('custo_sem_heroi')
CUS=META+JOG;CID=[d['id'] for d in CUS]
POOL={c['id']:c for c in json.load(open('balance/custom/pool.json'))['pool']}
REL={r['id']:r for r in json.load(open('balance/custom/pool.json'))['relics']}
NM={}
for fn in glob.glob('game_v65_teste/dist/*.js'):
  t=open(fn,errors='ignore').read()
  for m in re.finditer(r'"id": "([a-z_0-9]+)", "index": \d+, "name": "([^"]+)"',t):NM.setdefault(m.group(1),m.group(2))
  for m in re.finditer(r"id:'([a-z_0-9]+)',name:'([^']+)'",t):NM.setdefault(m.group(1),m.group(2))
RAR=['Comum','Rara','Épica','Ultra rara'];PRICE=[10,15,20,25]
def w(tag,deck,lvs=range(1,19)):
  rs=[json.loads(l) for lv in lvs for f in [f'{O}{tag}/E{lv:02d}_{deck}.jsonl'] if os.path.exists(f) for l in open(f)]
  return 100*sum(r['result']=='victory' for r in rs)/len(rs) if rs else None
ss=getSampleStyleSheet();H=ss['Heading2'];B=ss['BodyText'];B.fontSize=8.5;B.leading=11
from reportlab.lib.styles import ParagraphStyle
SC=ParagraphStyle('sc',parent=B,fontSize=7.5,leading=9)
def cell_color(v):
  if v is None:return colors.white
  x=max(0,min(1,v/90));return colors.Color(1-0.55*x,1-0.15*x,1-0.55*x)
def matriz(tag,titulo,CID,lvs=range(1,19),nota=''):
  cw={d:w(tag,d,lvs) for d in CID};pw={d:w(tag,d,lvs) for d in PRE}
  head=['Deck pronto','Vitória']+[f'{d}\n{cw[d]:.0f}%' for d in CID]+['Média\ncustom']
  rows=[head];sty=[('GRID',(0,0),(-1,-1),0.3,colors.grey),('FONTSIZE',(0,0),(-1,-1),7.5),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#dde4ee')),('ALIGN',(1,0),(-1,-1),'CENTER'),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('TOPPADDING',(0,0),(-1,-1),1.5),('BOTTOMPADDING',(0,0),(-1,-1),1.5)]
  avgc=sum(cw.values())/len(cw)
  for i,p in enumerate(sorted(PRE,key=lambda d:-pw[d])):
    r=[p,f'{pw[p]:.0f}%']
    for j,c in enumerate(CID):
      dlt=cw[c]-pw[p];r.append(f'+{dlt:.0f}' if dlt>=0 else f'{dlt:.0f}');sty.append(('BACKGROUND',(2+j,1+i),(2+j,1+i),cell_color(dlt)))
    r.append(f'+{avgc-pw[p]:.0f}');rows.append(r)
  pm=sum(pw.values())/len(pw)
  rows.append(['Média 24 prontos',f'{pm:.0f}%']+[f'+{cw[c]-pm:.0f}' for c in CID]+[f'+{avgc-pm:.0f}'])
  sty+= [('FONTNAME',(0,len(rows)-1),(-1,len(rows)-1),'Helvetica-Bold'),('BACKGROUND',(0,len(rows)-1),(-1,len(rows)-1),colors.HexColor('#eeeeee'))]
  t=Table(rows,repeatRows=1,colWidths=[88,40]+[50]*len(CID)+[44]);t.setStyle(TableStyle(sty))
  return [Paragraph(titulo,H),Paragraph(nota,B),Spacer(1,4),t],cw,pw
story=[Paragraph('Matriz deck custom × deck pronto (endgame)',ss['Title']),
Paragraph('Cada célula = % de vitória do deck custom (coluna) menos % de vitória do deck pronto (linha), em pontos percentuais, no mesmo endgame (mesmos níveis, mesmas seeds). '
'Endgame corrigido: teto de árvore por nível (cap300 no nível 1 → árvore cheia do 14 em diante). 15 seeds por nível; cada deck tem 270 runs nos 18 níveis (margem de ±6 pontos por deck). '
'Verde mais forte = custom muito melhor. Linhas ordenadas do pronto mais forte para o mais fraco.',B),Spacer(1,8)]
MID=[d['id'] for d in META];JID=[d['id'] for d in JOG];cw6={};cwh={}
blk,a,pw6=matriz('cadj_t6','1a. C ajustada (boss do mapa 1 × 0,9), escala teto 6 — decks custom META',MID);cw6.update(a);story+=blk+[PageBreak()]
blk,a,_=matriz('cadj_t6','1b. C ajustada, escala teto 6 — decks custom DE JOGADOR (não meta)',JID);cw6.update(a);story+=blk+[PageBreak()]
blk,a,pwh=matriz('hoje_cheia','2a. Hoje (jogo atual, escala cheia) — decks custom META',MID);cwh.update(a);story+=blk+[PageBreak()]
blk,a,_=matriz('hoje_cheia','2b. Hoje (jogo atual, escala cheia) — decks custom DE JOGADOR (não meta)',JID);cwh.update(a);story+=blk+[PageBreak()]
# por bloco de níveis
story.append(Paragraph('3. Custom × prontos por faixa de nível (vitória %)',H))
rows=[['Faixa','Hoje: prontos','Hoje: jogador','Hoje: meta','C t6: prontos','C t6: jogador','C t6: meta']]
for a,b in[(1,3),(4,6),(7,9),(10,12),(13,15),(16,18)]:
  L=range(a,b+1)
  av=lambda t,ds:sum(w(t,d,L) for d in ds)/len(ds)
  rows.append([f'{a}–{b}']+[f'{av(t,ds):.0f}' for t in('hoje_cheia','cadj_t6') for ds in(PRE,JID,MID)])
t=Table(rows,colWidths=[50,72,72,58,82,82,58]);t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.3,colors.grey),('FONTSIZE',(0,0),(-1,-1),8.5),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#dde4ee')),('ALIGN',(1,0),(-1,-1),'CENTER')]))
story+=[t,Spacer(1,6),Paragraph('Média de vitória (%) de cada grupo de decks em cada faixa de nível do endgame.',B),PageBreak()]
# composição dos decks custom
story.append(Paragraph('4. Composição dos decks custom (todos seguem a regra do herói: no máximo 1 herói, 1 cópia)',H))
story.append(Paragraph('Todos com 20 cartas. Custo = soma do preço de cada carta pela raridade (Comum 10, Rara 15, Épica 20, Ultra rara 25 💎 por cópia), sem o herói (preço da Lendária a definir). custom1L–custom6: decks "meta", montados por busca automática; custom1L e custom2L revisados para a regra do herói. jog1–jog6L: decks de jogador, montados à mão como alguém testando opções.'.replace('💎','diamantes'),B))
for d in CUS:
  blk=[Spacer(1,6)];blk.append(Paragraph(f"<b>{d['id']}</b> — {d['tema']} · relíquia inicial: <b>{NM.get(d['startRelic'],REL.get(d['startRelic'],{}).get('name',d['startRelic']))}</b> ({d['startRelic']}) · custo {d.get('custo_diamantes')} diamantes · vitória: hoje {cwh[d['id']]:.0f}%, C teto 6 {cw6[d['id']]:.0f}%",B))
  rows=[['Carta','id','Cópias','Raridade','Herói','Traços (facção, classe, atributo)','Custo']]
  for c,n in d['counts'].items():
    p=POOL.get(c,{});r=p.get('rarity',0)
    rows.append([Paragraph(NM.get(c,c),SC),Paragraph(c,SC),str(n),'Lendária' if p.get('hero') else RAR[r],'sim' if p.get('hero') else '',Paragraph(', '.join(p.get('traits',[])),SC),'a definir' if p.get('hero') else str(n*PRICE[r])])
  t=Table(rows,colWidths=[100,95,38,55,34,165,40],repeatRows=1);t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.3,colors.grey),('FONTSIZE',(0,0),(-1,-1),7.5),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#dde4ee')),('VALIGN',(0,0),(-1,-1),'MIDDLE')]))
  blk.append(t);story.append(KeepTogether(blk))
doc=SimpleDocTemplate('balance/calibracao/matriz_custom.pdf',pagesize=A4,topMargin=28,bottomMargin=28,leftMargin=30,rightMargin=30)
doc.build(story)
md=['# Matriz custom × pronto (endgame corrigido, C ajustada teto 6)','','| Pronto | Hoje | C teto 6 | '+' | '.join(f'{c} ({cw6[c]:.0f}%)' for c in CID)+' |','|---|---|---|'+'---|'*len(CID)]
for p in sorted(PRE,key=lambda d:-pw6[d]):md.append(f'| {p} | {pwh[p]:.0f} | {pw6[p]:.0f} | '+' | '.join(f'+{cw6[c]-pw6[p]:.0f}' for c in CID)+' |')
open('balance/calibracao/matriz_custom.md','w').write('\n'.join(md)+'\n');print('ok')
