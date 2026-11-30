/* Teste (29/11/2026): níveis de inteligência da IA inimiga. Valem no jogo todo (base e endgame).
 * Nível = mapa + degrau do tipo de luta (simples 0, elite 1, ordem 2, boss 3), no máximo 4.
 * Isso dá a escada harmônica pedida pelo Carlos: simples do mapa 2 = elite do mapa 1; elite do mapa 2 = ordem do mapa 1.
 *  1: como a batalha simples de hoje (força bruta).
 *  2: joga por traits e estratégia do deck (o que a elite já fazia).
 *  3: + posicionamento reativo: lê o tabuleiro do jogador da rodada anterior (o jogador também vê o da IA).
 *  4: + renova a mão como o jogador (1 de energia) quando a mão não serve.
 * Raids (formação própria), treino e tutorial não usam níveis. Os fatores e barreiras continuam como estão. */
(function(root){'use strict';
const G=root.Game,A=root.JourneyActs;
const TUNE=root.JOURNEY_AI_TUNE=Object.assign({enabled:true,max:4,refreshMax:2,minEnergy:2,place:true,refresh:true},root.JOURNEY_AI_TUNE||{});
const BY=G.BY,ORDER=['blackfang','dawncrest'];
function base(ai){return ai?.elite?2:1;}
function rank(n){if(!n)return 0;if(n.type==='boss')return 3;if(ORDER.includes(n.campaign))return 2;if(n.type==='elite')return 1;return 0;}
function level(s,ai){if(!TUNE.enabled||!s||s.raid||s.training||s.tutorialReplay||s.tutorialOpponent)return base(ai);
 const a=A?.act?.(s)||1;return Math.max(base(ai),Math.min(TUNE.max,a+rank(s.current)));}
/* O tabuleiro do jogador desta rodada fica guardado; a IA só o usa na preparação da rodada seguinte. */
function record(s){if(!s.ai||s.raid)return;s.ai.seen=s.board.flatMap((id,pos)=>{const c=id&&G.card(s,id);return c?[{type:c.type,pos}]:[];});}
const threat=t=>t.atk/t.rate;
/* Posicionamento reativo (nível 3+):
 * - tanques (corpo a corpo mais resistentes) na frente das colunas onde o jogador tem mais ameaça;
 * - corpo a corpo de dano nas colunas onde o jogador tem atiradores sem proteção (flanco);
 * - médio alcance atrás dos próprios tanques; longo alcance nas colunas mais seguras. */
function place(s,ai,placed){if(!TUNE.place||!(ai.level>=3)||!ai.seen?.length||!placed.length)return false;
 const front=[0,0,0,0,0],back=[0,0,0,0,0];
 for(const u of ai.seen){const t=BY[u.type];if(!t)continue;const col=u.pos%5;if(t.range>100)back[col]+=threat(t);else front[col]+=threat(t);}
 const total=front.map((f,i)=>f+back[i]*.5),cols=[0,1,2,3,4];
 const melee=placed.filter(c=>BY[c.type].range<=62),mid=placed.filter(c=>BY[c.type].range>62&&BY[c.type].range<=100),far=placed.filter(c=>BY[c.type].range>100);
 const tough=c=>{const t=BY[c.type];return t.hp*(1+t.defense/100)/(1+threat(t)/20);};
 melee.sort((a,b)=>tough(b)-tough(a));const nTank=Math.ceil(melee.length/2),tanks=melee.slice(0,nTank),dps=melee.slice(nTank);
 const board=Array(15).fill(null),put=(c,row,order)=>{for(const r of [row,1,row===2?0:2])for(const col of order){const p=r*5+col;if(!board[p]){board[p]=c.uid;return p;}}const p=board.indexOf(null);board[p]=c.uid;return p;};
 const byThreat=[...cols].sort((a,b)=>total[b]-total[a]||Math.abs(a-2)-Math.abs(b-2));
 const flank=[...cols].sort((a,b)=>(back[b]-front[b])-(back[a]-front[a])||Math.abs(a-2)-Math.abs(b-2));
 const safe=[...cols].sort((a,b)=>total[a]-total[b]||Math.abs(a-2)-Math.abs(b-2));
 const tankCols=[];for(const c of tanks)tankCols.push(put(c,0,byThreat)%5);
 for(const c of dps)put(c,0,flank);
 const behind=[...tankCols,...byThreat.filter(c=>!tankCols.includes(c))];for(const c of mid)put(c,1,behind);
 for(const c of far)put(c,2,safe);
 ai.board=board;ai.reactive=(ai.reactive||0)+1;return true;}
/* Renovação de mão (nível 4): mesmo custo do jogador (1 de energia), até refreshMax por rodada.
 * Renova quando há espaço no campo e a mão não tem carta jogável, ou (da 2ª rodada em diante) nenhuma carta útil:
 * que funda, repita um tipo já em jogo ou feche um patamar de trait. */
function useful(ai,c,lookup){const own=[...ai.board,...ai.bench].filter(Boolean).map(lookup);if(own.some(v=>v.type===c.type))return true;
 const tc=G.counts(ai.board.filter(Boolean).map(lookup));return BY[c.type].traits.some(tr=>{const tiers=root.JourneyTraits?.D?.[tr]?.thresholds||[2,4];return tc[tr]===tiers[0]-1||tc[tr]===tiers[1]-1;});}
function refresh(s,ai,lookup){if(!(ai.level>=4)||!TUNE.enabled||!TUNE.refresh)return false;if(ai.refreshRound!==s.round){ai.refreshRound=s.round;ai.refreshes=0;}
 if(ai.refreshes>=TUNE.refreshMax||ai.energy<TUNE.minEnergy||!ai.hand.length)return false;
 const on=ai.board.filter(Boolean);if(on.length>=G.maxUnits(s,true))return false;
 const playable=ai.hand.map(lookup).filter(c=>G.cost(c)<=ai.energy);
 if(playable.length&&((s.round||1)<2||playable.some(c=>useful(ai,c,lookup))))return false;
 ai.discard.push(...ai.hand);ai.hand=[];ai.energy--;
 for(let i=0;i<4;i++){if(!ai.draw.length){ai.draw=G.shuffle(ai.discard,()=>G.random(s));ai.discard=[];}if(ai.draw.length)ai.hand.push(ai.draw.pop());}
 ai.refreshes++;ai.refreshTotal=(ai.refreshTotal||0)+1;return true;}
root.JourneyAI={TUNE,level,record,place,refresh};
})(typeof globalThis!=='undefined'?globalThis:this);
