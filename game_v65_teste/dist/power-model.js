/* Teste (30/11/2026): modelo de poder aprovado pelo Carlos (etapa 5). Desligado por padrão.
 * força do inimigo = F50(luta, tipo) × k × g^(degrau do tipo + progresso no mapa) × [W se boss] × (ganho da árvore ÷ ganho com 20 nós)^α
 *  - F50: escala em que o jogador simulado (20 nós) empata (50%) com o inimigo real daquela luta, medida na etapa 6b.
 *    Tira da conta a força própria de cada inimigo (deck, níveis, relíquias), que também cresce ao longo do mapa;
 *  - degrau do tipo: simples 0, elite 1, ordem 2, boss 3; progresso: (luta da run − 1)/9, ou seja, +1 degrau por mapa, contínuo;
 *  - ganho da árvore: poder com N nós ÷ poder com 20 nós, medido por duelo de referência (etapa 6).
 * Substitui o fator do mapa, as barreiras (entrada, ordem, boss) e a etapa. Raids e Titãs mantêm o sistema próprio.
 * Fatores próprios de cada boss, desafios e vantagens continuam valendo por cima. */
(function(root){'use strict';
const G=root.Game,A=root.JourneyActs;if(!A)return;
const M=root.JOURNEY_POWER_MODEL||{on:false};
const ORDER=['blackfang','dawncrest'],TYPES=['simples','elite','ordem','boss'];
function nodes(){const u=root.JourneyTree?.profile?.()?.unlocked||root.Progress?.profile?.skillTree?.unlocked||[];return u.filter(id=>id!=='origin').length;}
function interp(xs,ys,x){if(x<=xs[0])return ys[0];for(let i=1;i<xs.length;i++)if(x<=xs[i]){const t=(x-xs[i-1])/(xs[i]-xs[i-1]);return ys[i-1]+t*(ys[i]-ys[i-1]);}return ys[ys.length-1];}
function rank(n){if(!n)return 0;if(n.type==='boss')return 3;if(ORDER.includes(n.campaign))return 2;if(n.type==='elite')return 1;return 0;}
function fightIndex(s){const a=A.act(s)||1,ls=Math.min(9,Math.max(1,A.localStage(s)||1));return (a-1)*9+ls;}
function f50(k,r){const row=M.f50?.[TYPES[r]];if(!row)return 1;const xs=row.k,ys=row.v;return Math.exp(interp(xs,ys.map(Math.log),k));}
function value(s){const k=fightIndex(s),r=rank(s.current),t=M.tree?interp(M.tree.nodes,M.tree.gain,nodes()):1;
 /* variante 2 (30/11): M.kt = nível por tipo [simples, elite, ordem, boss], crescente; g vira só o degrau entre mapas */
 /* alavanca 7 (30/11): M.b1 suaviza só o boss do mapa 1 (≤ 1, nunca acima do boss do mapa 2) */
 /* alavanca 8 (01/12): M.b3 reforça só o boss do mapa 3 (≥ 1), para ficar acima do boss do mapa 2 */
 if(M.kt)return f50(k,r)*M.kt[r]*(r===3&&k<=9?Math.min(1,M.b1||1):1)*(r===3&&k>=19?Math.max(1,M.b3||1):1)*Math.pow(M.g,(k-1)/9)*Math.pow(t,M.alpha);
 return f50(k,r)*M.k*Math.pow(M.g,r+(k-1)/9)*(r===3?M.W:1)*Math.pow(t,M.alpha);}
const power0=A.power;
A.power=function(s){if(!M.on||!s||s.training||s.tutorialReplay||s.raid||!s.current)return power0(s);
 const sf=0.8+Math.min(8,(A.localStage(s)||s.mapBattles||1)-1)*0.02;return value(s)/sf;};
A.powerModel={M,value,fightIndex,rank,nodes,f50};
})(typeof globalThis!=='undefined'?globalThis:this);
