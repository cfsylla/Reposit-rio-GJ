# Tabela do teste do herói com sinergia: hs_ (com herói ×1) vs hn_ (sem herói, +1 cópia), jogo de hoje, endgame corrigido, 18 níveis × 15 seeds.
import json,os,math
R='/home/user/Reposit-rio-GJ';os.chdir(R)
D=json.load(open('balance/custom/decks_heroi_sinergia.json'))['decks']
O='balance/out/r3b/hoje_cheia/'
def w(d):
  rs=[json.loads(l) for lv in range(1,19) for l in open(f'{O}E{lv:02d}_{d}.jsonl')]
  return [r['result']=='victory' for r in rs]
rows=[]
for d in D:
  if not d['id'].startswith('hs_'):continue
  h=d['heroi'];a=w('hs_'+h);b=w('hn_'+h)
  # pareado por (nível, seed): mesma ordem
  diff=[x-y for x,y in zip(a,b)];n=len(diff);m=sum(diff)/n
  sd=math.sqrt(sum((x-m)**2 for x in diff)/(n-1)) if n>1 else 0
  rows.append((h,d['faccao'],d['membros_faccao'],100*sum(a)/n,100*sum(b)/n,100*m,196*sd/math.sqrt(n)))
rows.sort(key=lambda r:-r[5])
L=['| Herói | Facção | Membros da facção | Com herói | Sem herói | Diferença | Margem ± |','|---|---|---|---|---|---|---|']
for h,f,mf,a,b,dd,mg in rows:L.append(f'| {h} | {f} | {mf}{" (fraca)" if mf<5 else ""} | {a:.0f}% | {b:.0f}% | {dd:+.0f} | {mg:.0f} |')
avg=sum(r[5] for r in rows)/len(rows)
L.append(f'\nMédia da diferença: {avg:+.1f} pontos ({len(rows)} heróis).')
open('balance/custom/heroi_sinergia.md','w').write('# Herói ×1 com sinergia de facção (jogo de hoje, endgame corrigido)\n\n'+'\n'.join(L)+'\n');print('\n'.join(L))
