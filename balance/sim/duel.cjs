/* Duelo de referência (etapa 6, 30/11/2026): mede o poder do jogador num ponto da run.
 * Copia o estado no início de uma luta e coloca a cópia contra um inimigo FIXO (deck de referência, nível 0, sem relíquias,
 * IA nível 1) em escalas de vida/ataque variáveis, por escada adaptativa (vitória → escala ×1,15; derrota → ÷1,15).
 * A run real não é tocada: o estado é clonado e o perfil global é salvo e restaurado.
 * Saída: lista [escala, venceu] por duelo; o ponto de 50% (nota de poder) é estimado depois, por regressão logística. */
'use strict';
const { G, P, A, CH } = require('./engine.cjs');
const Pol = require('./policy.cjs');
const REF = { warrior: 3, lancer: 3, bastion: 3, ranger: 3, archer: 2, fighter: 2, priestess: 2, musketeer: 2 };
const STEP = 1.15;
let duelScale = null, warm = { seed: null, scale: 1 };
if (CH && CH.enemyStats) { const es = CH.enemyStats; CH.enemyStats = function (s, c, st) { const r = es(s, c, st); if (duelScale) { st.hp *= duelScale; st.atk *= duelScale; } return r; }; }
function refAI(s) {
  const cards = Object.entries(REF).flatMap(([type, n], i) => Array.from({ length: n }, (_, k) => ({ uid: 'ref' + i + '_' + k, type, level: 0 })));
  return { cards, draw: G.shuffle(cards.map(c => c.uid), () => G.random(s)), discard: [], hand: [], board: Array(15).fill(null), bench: Array(6).fill(null), fusions: {}, deployedAt: {}, deploySerial: 0, lastRound: 0, energy: 0, elite: false, deckId: 'ref', deckName: 'Referência', strategy: 'balanced', boostedTypes: [], artifacts: [], bag: { items: [] }, relicTests: [], relicRolls: 0 };
}
function one(base, scale, rep, pol) {
  const s = structuredClone(base);
  s.randomState = (base.randomState ^ Math.imul(rep + 1, 0x9e3779b1)) >>> 0; s.seed = (base.seed + rep * 7919) >>> 0;
  delete s.raid; delete s.bossEncounter; s.eventEncounter = null;
  s.current = { ...s.current, id: 'duel', type: 'battle', campaign: null, forceId: null, bossId: null, trueBoss: false, statBonus: 0 };
  s.score = [0, 0]; s.ai = refAI(s);
  const pw = A.power, ls = A.localStage; A.power = () => 1; A.localStage = () => 1; duelScale = scale / 0.8;
  let win = null;
  try {
    for (let g = 0; g < 12 && win === null; g++) {
      if (s.phase !== 'prep') break;
      Pol.prep(s, pol, {});
      const b = G.createBattle(s); if (!b) { win = false; break; }
      while (!b.result && b.time < 200) G.step(b, 1 / 60);
      const res = b.result || 'draw';
      s.training = { wins: 3 }; G.finish(s, res); delete s.training;
      if (s.phase === 'victory') win = true; else if (s.phase === 'defeat') win = false; else if (s.phase === 'roundResult') G.nextRound(s);
    }
  } finally { A.power = pw; A.localStage = ls; duelScale = null; }
  return win === null ? false : win;
}
function measure(s, pol, n) {
  if (s.phase !== 'prep') return null;
  const prof = JSON.stringify(P.profile), out = [];
  if (warm.seed !== s.seed) warm = { seed: s.seed, scale: 1 };
  let scale = warm.scale;
  try {
    for (let i = 0; i < n; i++) { const w = one(s, scale, i, pol); out.push([Math.round(scale * 1000) / 1000, w ? 1 : 0]); scale = w ? scale * STEP : scale / STEP; }
    warm.scale = Math.exp(out.slice(-6).reduce((a, x) => a + Math.log(x[0]), 0) / Math.min(6, out.length));
  } finally { const p = JSON.parse(prof); for (const k of Object.keys(P.profile)) delete P.profile[k]; Object.assign(P.profile, p); }
  return out;
}
/* Modo "real": a cópia enfrenta o INIMIGO REAL daquela luta (mesmo deck, IA, relíquias, boss), com toda a escala atual do jogo,
 * multiplicada por uma escala extra. O ponto de 50% (margem m) diz quanto o inimigo atual teria de crescer para virar cara ou coroa.
 * Raids, True Boss e eventos ficam de fora. */
const warmReal = {};
function oneReal(base, scale, rep, pol) {
  const s = structuredClone(base);
  s.randomState = (base.randomState ^ Math.imul(rep + 1, 0x9e3779b1)) >>> 0; s.seed = (base.seed + rep * 7919) >>> 0;
  duelScale = scale; let win = null;
  try {
    for (let g = 0; g < 14 && win === null; g++) {
      if (s.phase !== 'prep') break;
      Pol.prep(s, pol, {});
      const b = G.createBattle(s); if (!b) { win = false; break; }
      while (!b.result && b.time < 200) G.step(b, 1 / 60);
      const need = s.current.type === 'boss' ? 4 : 3;
      s.training = { wins: need }; G.finish(s, b.result || 'draw'); delete s.training;
      if (s.phase === 'victory') win = true; else if (s.phase === 'defeat') win = false; else if (s.phase === 'roundResult') G.nextRound(s);
    }
  } finally { duelScale = null; }
  return !!win;
}
function measureReal(s, pol, n) {
  if (s.phase !== 'prep' || s.raid || s.current?.trueBoss || s.eventEncounter || s.bossEncounter?.form === 2) return null;
  const r = s.current.type === 'boss' ? 'boss' : ['blackfang', 'dawncrest'].includes(s.current.campaign) ? 'ordem' : s.current.type === 'elite' ? 'elite' : 'simples';
  const ls = A.localStage(s), cur = (0.8 + Math.min(8, (ls || s.mapBattles || 1) - 1) * 0.02) * A.power(s);
  const prof = JSON.stringify(P.profile), out = [];
  const key = s.seed + ':' + r; let scale = warmReal[key] || (r === 'boss' ? 1 : 1.3);
  try {
    for (let i = 0; i < n; i++) { const w = oneReal(s, scale, i, pol); out.push([Math.round(scale * 1000) / 1000, w ? 1 : 0]); scale = w ? scale * STEP : scale / STEP; }
    warmReal[key] = Math.exp(out.slice(-6).reduce((a, x) => a + Math.log(x[0]), 0) / Math.min(6, out.length));
  } finally { const p = JSON.parse(prof); for (const k of Object.keys(P.profile)) delete P.profile[k]; Object.assign(P.profile, p); }
  return { type: r, cur: Math.round(cur * 10000) / 10000, ls, duel: out };
}
module.exports = { measure, measureReal, REF };
