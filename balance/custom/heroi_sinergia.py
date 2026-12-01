# Teste do herói com sinergia (01/12): para cada um dos 17 heróis, deck da facção dele COM o herói ×1 contra o MESMO deck SEM o herói
# (+1 cópia de um personagem da facção no lugar). Regra em validação: herói Lendário, 1 por deck, 1 cópia.
# Deck da facção: membros não-herói da facção do herói, mais raros primeiro, até 4 cópias, até completar 19 cartas; se a facção não
# completa, entram cartas que dividem um atributo (2º/3º traço) com o herói. Relíquia igual nas duas versões (banner).
# Medição: endgame corrigido (teto de árvore por nível), jogo de hoje, 18 níveis × 15 seeds. 1 núcleo, para não atrasar a rodada 4.
import json,os,subprocess,time
R='/home/user/Reposit-rio-GJ';os.chdir(R)
def say(*a):print(time.strftime('%H:%M'),*a,flush=True)
P={c['id']:c for c in json.load(open('balance/custom/pool.json'))['pool']}
EL={}
for l in open('balance/out/endgame/e9_jobs.txt'):
  p=l.split();EL[int(p[0][4:])]=(p[1],p[5:])
decks=[]
for h in sorted(k for k in P if P[k].get('hero')):
  fac,attrs=P[h]['traits'][0],P[h]['traits'][1:]
  mem=sorted([k for k in P if not P[k].get('hero') and P[k]['traits'][0]==fac],key=lambda k:(-P[k]['rarity'],k))
  ext=sorted([k for k in P if not P[k].get('hero') and P[k]['traits'][0]!=fac and set(P[k]['traits'][1:])&set(attrs)],key=lambda k:(-len(set(P[k]['traits'][1:])&set(attrs)),-P[k]['rarity'],k))
  cnt={};need=19
  for k in mem+ext:
    if need<=0:break
    n=min(4,need);cnt[k]=n;need-=n
  com=dict(cnt);com[h]=1
  sem=dict(cnt);add=next((k for k in mem+ext if cnt.get(k,0)<4),None)
  if add is None:continue
  sem[add]=sem.get(add,0)+1
  decks.append({'id':f'hs_{h}','heroi':h,'faccao':fac,'membros_faccao':len(mem),'counts':com,'startRelic':'banner'})
  decks.append({'id':f'hn_{h}','heroi':None,'faccao':fac,'membros_faccao':len(mem),'counts':sem,'startRelic':'banner'})
DF='balance/custom/decks_heroi_sinergia.json';json.dump({'note':'Teste do herói com sinergia: hs_ = com herói ×1, hn_ = mesmo deck sem herói.','decks':decks},open(DF,'w'),indent=1)
say('decks',len(decks))
OUT='balance/out/r3b/hoje_cheia';V='balance/out/r3/variantes/hoje.json'
for lv in range(1,19):
  for d in decks:
    out=f'{OUT}/E{lv:02d}_{d["id"]}.jsonl'
    if os.path.exists(out):continue
    cap,args=EL[lv]
    subprocess.run(['node','balance/sim/run.cjs','--decks',d['id'],'--seeds','1-15','--tree',cap,'--treebuy','all','--events','safe','--shop','balanced']+args+['--out',out+'.tmp'],env=dict(os.environ,GJ_ROOT='game_v65_teste',GJ_DECKS=os.path.abspath(DF),GJ_TREE_VARIANT=V),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    if os.path.exists(out+'.tmp'):os.rename(out+'.tmp',out)
  say('nível',lv)
say('SINERGIA_DONE')
