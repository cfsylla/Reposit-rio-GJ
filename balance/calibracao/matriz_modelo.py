# Etapa 7d: fator total do inimigo por luta e tipo, hoje vs modelo (melhor candidato), em 0, 20 e 45 nós.
import json,math,sys
D=json.load(open('balance/calibracao/modelo_dados.json'))
x=[float(v) for v in sys.argv[1].split(',')] if len(sys.argv)>1 else [0.4,1.075,1.413,0.347]
k0,g,W,al=x
MP=[1,1.16,1.235];B={'ordem':[1.122,1.12,1.2],'entrada':[1,1.118,1.24],'boss':[1.022,1.071,1.2]}
T=['simples','elite','ordem','boss'];RK=dict(zip(T,range(4)))
def interp(xs,ys,v):
  if v<=xs[0]:return ys[0]
  for i in range(1,len(xs)):
    if v<=xs[i]:t=(v-xs[i-1])/(xs[i]-xs[i-1]);return ys[i-1]+t*(ys[i]-ys[i-1])
  return ys[-1]
def f50(t,k):r=D['f50'][t];return math.exp(interp(r['k'],[math.log(v) for v in r['v']],k))
def hoje(t,a,ls):
  b=B['boss'][a-1] if t=='boss' else B['ordem'][a-1] if t=='ordem' else (B['entrada'][a-1] if ls<=2 else 1)
  return (0.8+min(8,ls-1)*0.02)*MP[a-1]*b
def modelo(t,a,ls,n):
  k=(a-1)*9+ls;tg=interp(D['tree']['nodes'],D['tree']['gain'],n)
  return f50(t,k)*k0*g**(RK[t]+(k-1)/9)*(W if t=='boss' else 1)*tg**al
OK={'simples':[1,2,4,5,7,8],'elite':[1,2,4,5,7,8],'ordem':[3,6],'boss':[9]}
rows=[]
for a in(1,2,3):
  for ls in range(1,10):
    for t in T:
      if ls in OK[t]:rows.append((a,ls,t,hoje(t,a,ls),modelo(t,a,ls,0),modelo(t,a,ls,20),modelo(t,a,ls,45),f50(t,(a-1)*9+ls)))
if __name__=='__main__':
  print('| Mapa | Luta | Tipo | Hoje | Modelo 0 nós | Modelo 20 nós | Modelo 45 nós | Empate (F50) |\n|---|---|---|---|---|---|---|---|')
  for r in rows:print('| %d | %d | %s | %.2f | %.2f | %.2f | %.2f | %.2f |'%r)
