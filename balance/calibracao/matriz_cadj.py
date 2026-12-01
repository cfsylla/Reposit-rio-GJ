# Matriz de fatores: hoje × C ajustada (C + boss do mapa 1 suavizado), por mapa, luta e tipo; com 0, 20 e 45 nós. Gera .md e .pdf.
import json,math,sys
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate,Table,TableStyle,Paragraph,Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
D=json.load(open('balance/calibracao/modelo_dados.json'))
b1=float(sys.argv[1]) if len(sys.argv)>1 else 0.9
ks,re_,ro,rb,g,al=[0.555,1.058,1.0,1.427,1.021,0.491];KT=[ks,ks*re_,ks*re_*ro,ks*re_*ro*rb]
MP=[1,1.16,1.235];BAR={'ordem':[1.122,1.12,1.2],'entrada':[1,1.118,1.24],'boss':[1.022,1.071,1.2]}
T=['simples','elite','ordem','boss'];RK=dict(zip(T,range(4)))
def interp(xs,ys,v):
  if v<=xs[0]:return ys[0]
  for i in range(1,len(xs)):
    if v<=xs[i]:t=(v-xs[i-1])/(xs[i]-xs[i-1]);return ys[i-1]+t*(ys[i]-ys[i-1])
  return ys[-1]
def f50(t,k):r=D['f50'][t];return math.exp(interp(r['k'],[math.log(v) for v in r['v']],k))
def hoje(t,a,ls):
  b=BAR['boss'][a-1] if t=='boss' else BAR['ordem'][a-1] if t=='ordem' else (BAR['entrada'][a-1] if ls<=2 else 1)
  return (0.8+min(8,ls-1)*0.02)*MP[a-1]*b
def cadj(t,a,ls,n):
  k=(a-1)*9+ls;tg=interp(D['tree']['nodes'],D['tree']['gain'],n)
  return f50(t,k)*KT[RK[t]]*(b1 if t=='boss' and a==1 else 1)*g**((k-1)/9)*tg**al
OK={'simples':[1,2,4,5,7,8],'elite':[4,5,7,8],'ordem':[3,6],'boss':[9]}
LAYER=[1,3,5,6,8,10,11,13,15]
rows=[]
for a in(1,2,3):
  for ls in range(1,10):
    for t in T:
      if ls in OK[t]:rows.append([a,(a-1)*15+LAYER[ls-1],ls,t,hoje(t,a,ls),cadj(t,a,ls,0),cadj(t,a,ls,20),cadj(t,a,ls,45)])
H=['Mapa','Camada','Luta','Tipo','Hoje','C aj. 0 nós','C aj. 20 nós','C aj. 45 nós']
md=['# Matriz de fatores: hoje × C ajustada (boss do mapa 1 × %.2f)'%b1,'','Fator total de força do inimigo (vida e ataque) em cada luta. Na C ajustada o fator depende dos nós da árvore (peso α = 0,49). Raids e Titãs ficam fora: usam escala própria.','','| '+' | '.join(H)+' |','|'+'---|'*len(H)]
for r in rows:md.append('| %d | %d | %d | %s | %.2f | %.2f | %.2f | %.2f |'%tuple(r))
open('balance/calibracao/matriz_cadj.md','w').write('\n'.join(md)+'\n')
vals=[x for r in rows for x in r[4:]];lo,hi=min(vals),max(vals)
def col(v):
  t=(v-lo)/(hi-lo);return colors.Color(1,1-0.6*t,1-0.85*t)
data=[H]+[[r[0],r[1],r[2],r[3]]+['%.2f'%x for x in r[4:]] for r in rows]
st=[('GRID',(0,0),(-1,-1),0.3,colors.grey),('BACKGROUND',(0,0),(-1,0),colors.Color(.85,.85,.85)),('FONTSIZE',(0,0),(-1,-1),7),('ALIGN',(0,0),(-1,-1),'CENTER')]
for i,r in enumerate(rows,1):
  for j,x in enumerate(r[4:],4):st.append(('BACKGROUND',(j,i),(j,i),col(x)))
doc=SimpleDocTemplate('balance/calibracao/matriz_cadj.pdf',pagesize=A4,topMargin=24,bottomMargin=24)
ss=getSampleStyleSheet()
doc.build([Paragraph('Matriz de fatores: hoje × C ajustada (boss do mapa 1 × %.2f)'%b1,ss['Title']),Paragraph('Fator total de força do inimigo por luta. Cores: mais escuro = mais forte. Raids e Titãs ficam fora (escala própria).',ss['Normal']),Spacer(1,8),Table(data,style=TableStyle(st),repeatRows=1)])
print(len(rows),'linhas')
