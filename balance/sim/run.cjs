/* Full-run simulator on the real engine.
 * Usage: node balance/sim/run.cjs --decks vanguard,balanced --seeds 1-20 --prep smart --route greedy --events decline --tree none --out file.jsonl
 * Each run: fresh profile (tree preset), G.fresh(deck, seed), map routing, fights (real createBattle/step/finish),
 * shops/recruits/upgrades/relics/events, boss tree sessions, act transitions, until victory/defeat. */
'use strict';
const fs = require('node:fs');
const E = require('./engine.cjs');
const { G, P, C, A, Tree, TreeData } = E;
const Pol = require('./policy.cjs');

function args() {
  const a = {}, v = process.argv.slice(2);
  for (let i = 0; i < v.length; i += 2) a[v[i].replace(/^--/, '')] = v[i + 1];
  const range = x => { if (!x) return [1]; return x.split(',').flatMap(p => { const [lo, hi] = p.split('-').map(Number); return hi ? Array.from({ length: hi - lo + 1 }, (_, i) => lo + i) : [lo]; }); };
  return { decks: (a.decks || 'vanguard').split(','), seeds: range(a.seeds), prep: a.prep || 'smart', route: a.route || 'greedy', events: a.events || 'decline',
    tree: a.tree || 'none', challenges: a.challenges ? a.challenges.split(',').filter(Boolean) : null, blocks: a.blocks ? a.blocks.split('|').map(b => b.split(',').filter(Boolean)) : null, level: a.level ? Number(a.level) : null, advBlocks: a.advblocks ? a.advblocks.split('|').map(b => b.split(',').filter(Boolean)) : null, advantages: a.advantages || null, forcewin: a.forcewin === '1', shop: a.shop || 'upgrade-first', out: a.out, dt: Number(a.dt || 1 / 60), order: a.order || null, verbose: !!a.verbose, treebuy: a.treebuy || null };
}

/* Permanent tree presets (profile state BEFORE the run; in-run purchases still happen after each boss). */
const TREE_PRESETS = {
  none: [],
  // ~ a few runs of play: first nodes of four branches
  intermediate: ['pow_atk_1', 'vit_hp_1', 'def_armor_1', 'agi_rate_1', 'exp_gold_1', 'pow_atk_2', 'vit_hp_2', 'def_armor_2'],
  // many runs: all basics + specials on combat branches (no Marcos except devastating/survival)
  // ~10 runs of XP: 15 basic nodes spread over the combat branches + gold
  mid15: ['pow_atk_1', 'pow_atk_2', 'pow_atk_3', 'pow_atk_5', 'vit_hp_1', 'vit_hp_2', 'vit_hp_3', 'vit_hp_4', 'def_armor_1', 'def_armor_2', 'def_armor_3', 'def_armor_4', 'agi_rate_1', 'agi_rate_2', 'exp_gold_1'],
  // Carlos: intermediate profile = 20 to 30 of the 60 nodes (connected sets)
  mid20: ['pow_atk_1', 'pow_atk_2', 'pow_atk_3', 'pow_atk_5', 'pow_crit_2', 'vit_hp_1', 'vit_hp_2', 'vit_hp_3', 'vit_hp_4', 'def_armor_1', 'def_armor_2', 'def_armor_3', 'def_armor_4', 'agi_rate_1', 'agi_rate_2', 'agi_rate_3', 'agi_rate_4', 'exp_gold_1', 'exp_gold_2', 'exp_shop_1'],
  mid30: ['pow_atk_1', 'pow_atk_2', 'pow_atk_3', 'pow_atk_5', 'pow_crit_2', 'vit_hp_1', 'vit_hp_2', 'vit_hp_3', 'vit_hp_4', 'def_armor_1', 'def_armor_2', 'def_armor_3', 'def_armor_4', 'agi_rate_1', 'agi_rate_2', 'agi_rate_3', 'agi_rate_4', 'exp_gold_1', 'exp_gold_2', 'exp_shop_1',
    'first_impact', 'pow_crit_1', 'penetration', 'second_wind', 'formation', 'strong_shields', 'sprint', 'momentum', 'market', 'exp_shop_2'],
  mid25: ['pow_atk_1', 'pow_atk_2', 'pow_atk_3', 'pow_atk_5', 'pow_crit_2', 'vit_hp_1', 'vit_hp_2', 'vit_hp_3', 'vit_hp_4', 'def_armor_1', 'def_armor_2', 'def_armor_3', 'def_armor_4', 'agi_rate_1', 'agi_rate_2', 'agi_rate_3', 'agi_rate_4', 'exp_gold_1', 'exp_gold_2', 'exp_shop_1',
    'first_impact', 'second_wind', 'formation', 'sprint', 'market'],
  full: null,
  advanced: null, // filled below: every node except Expedition Marcos
};
TREE_PRESETS.full = Object.keys(TreeData.by).filter(id => id !== 'origin');
TREE_PRESETS.advanced = TreeData.nodes ? TreeData.nodes.filter(n => n.id !== 'origin' && !['expanded_bag', 'caravan'].includes(n.id)).map(n => n.id) : Object.keys(TreeData.by).filter(id => id !== 'origin' && !['expanded_bag', 'caravan'].includes(id));
/* capN: N tree points allocated with the simulator's buy policy (fixed order, then cheapest connected node). */
function allocate(budget) {
  const have = [], conn = id => TreeData.by[id].links.some(l => l === 'origin' || have.includes(l)), cost = id => TreeData.by[id].cost;
  let left = budget;
  for (;;) {
    let pick = TREE_BUY_ORDER.find(id => !have.includes(id) && conn(id) && cost(id) <= left);
    if (!pick) pick = TreeData.nodes.filter(n => !have.includes(n.id) && conn(n.id) && n.cost <= left).sort((x, y) => x.cost - y.cost || (x.category === 'expedition') - (y.category === 'expedition'))[0]?.id;
    if (!pick) return have; have.push(pick); left -= cost(pick);
  }
}
/* nodesN (round 3, Carlos 05/11: reference = node count, half tree = 30): first N nodes in the same buy policy, no budget limit. */
function allocateNodes(n) { const have = [], conn = id => TreeData.by[id].links.some(l => l === 'origin' || have.includes(l));
  while (have.length < n) { let pick = TREE_BUY_ORDER.find(id => !have.includes(id) && conn(id)); if (!pick) pick = TreeData.nodes.filter(x => x.id !== 'origin' && !have.includes(x.id) && conn(x.id)).sort((x, y) => x.cost - y.cost || (x.category === 'expedition') - (y.category === 'expedition'))[0]?.id; if (!pick) break; have.push(pick); }
  return have; }
function treePreset(name) { const m = /^cap(\d+)$/.exec(name || ''), k = /^nodes(\d+)$/.exec(name || ''); return m ? allocate(Number(m[1])) : k ? allocateNodes(Number(k[1])) : TREE_PRESETS[name]; }
const TREE_BUY_ORDER = ['pow_atk_1', 'vit_hp_1', 'def_armor_1', 'agi_rate_1', 'pow_atk_2', 'vit_hp_2', 'def_armor_2', 'agi_rate_2', 'pow_atk_3', 'vit_hp_3', 'vit_hp_4',
  'def_armor_3', 'def_armor_4', 'agi_rate_3', 'agi_rate_4', 'pow_atk_5', 'first_impact', 'second_wind', 'formation', 'strong_shields', 'sprint', 'momentum'];

function playFight(s, pol, rec, dt) {
  const fight = { act: A.act(s), layer: s.layer, type: s.current.type, campaign: s.current.campaign || null, force: s.current.forceId || null, bossId: s.current.bossId || null, raid: s.raid ? s.raid.kind || s.current.raidKind : null,
    event: !!s.eventEncounter, enemyRelics: [...(s.ai?.artifacts || [])], enemyLevels: s.ai?.cards ? [s.ai.cards.filter(c => c.level === 1).length, s.ai.cards.filter(c => c.level === 2).length] : null,
    relicOpp: s.relicOpportunities, reinf: s.ai?.reinforcedSwaps, challengeElite: !!s.current.challengeElite, supportConverted: !!s.current.supportConverted, stageGlobal: s.mapBattles, stageLocal: A.localStage(s), rounds: [], fusions: 0, energyLeft: [], playerLevels: [s.cards.filter(c => c.level === 1).length, s.cards.filter(c => c.level === 2).length], gold: s.gold, relics: [...s.artifacts] };
  if (process.env.GJ_DUEL_REAL && !s.eventEncounter) fight.real = require('./duel.cjs').measureReal(s, pol, Number(process.env.GJ_DUEL_REAL));
  if (process.env.GJ_DUEL && !s.eventEncounter) fight.duel = require('./duel.cjs').measure(s, pol, Number(process.env.GJ_DUEL));
  for (let guard = 0; guard < 40; guard++) {
    if (s.phase === 'prep') {
      if (C.stuck(s)) { C.concede(s); fight.conceded = true; break; }
      Pol.prep(s, pol, fight);
      const b = G.createBattle(s);
      if (!b) { fight.noUnits = true; // cannot field anyone: treat as forced loss via concede path if possible
        if (C.concede && C.concede(s)) break; s.phase = 'defeat'; P.finish(s, 'defeat'); break; }
      const limit = s.raid ? 900 : 200;
      while (!b.result && b.time < limit) G.step(b, dt);
      if (!b.result) { fight.stalled = true; b.result = 'draw'; }
      fight.energyLeft.push(s.energy);
      fight.rounds.push({ r: b.result, t: Math.round(b.time * 10) / 10, mine: b.units.filter(u => !u.side).length, alive: b.units.filter(u => !u.side && u.hp > 0).length,
        foes: b.units.filter(u => u.side).length, bossHp: s.raid ? Math.round(E.R.health(b)) : undefined });
      // FIXTURE ONLY (--forcewin): record the real result, then resolve the round as a win so the run
      // continues and enemy/economy exposure at later stages can be observed. Never a difficulty measure.
      if (pol.forcewin && b.result !== 'win') { fight.forced = (fight.forced || 0) + 1; G.finish(s, 'win'); } else G.finish(s, b.result);
      continue;
    }
    if (s.phase === 'roundResult') { G.nextRound(s); continue; }
    break;
  }
  fight.result = s.phase === 'defeat' || (s.phase === 'tree' && Tree.ensure(s)?.session?.kind === 'defeat') ? 'loss' : 'win';
  fight.score = [...s.score];
  fight.ai = s.ai ? [s.ai.level ?? null, s.ai.reactive || 0, s.ai.refreshTotal || 0] : null;
  rec.fights.push(fight);
}

function doShop(s, pol, rec) {
  const spend = (what, amt) => { rec.spent[what] = (rec.spent[what] || 0) + amt; };
  // 'balanced' shop policy: first secure a good relic that fits (while the bag holds < 4), then upgrades, then cards.
  // GJ_RELIC_CAP (09/11): limite de relíquias para o robô comprar na loja (padrão 4); relíquias vazias de teste não contam
  if (pol.shop === 'balanced' && s.artifacts.filter(id => !id.startsWith('vazia_')).length < Number(process.env.GJ_RELIC_CAP || 4) && process.env.GJ_NO_RELICS !== '1') {
    const ri = s.offers.artifacts.map((id, i) => [id, i]).filter(([id]) => id && Pol.relicRank(id) <= 14).sort((a, b) => Pol.relicRank(a[0]) - Pol.relicRank(b[0]));
    for (const [id, i] of ri) { const p = G.price(s, 'artifacts', id); if (s.gold >= p && G.packBag([...s.artifacts, id], s) && G.buy(s, 'artifacts', i)) { const before = s.gold; Pol.placeRelic(s, true); spend('relic', before - s.gold); break; } }
  }
  for (let k = 0; k < 12; k++) {
    let acted = false;
    // 1) upgrade most valuable card
    const t = Pol.bestUpgradeTarget(s);
    if (t) { const p = G.price(s, 'upgrade', t.uid); if (s.gold >= p && (pol.shop !== 'cards-first' || k > 2) && G.shopService(s, 'upgrade', t.uid)) { spend('upgrade', p); acted = true; continue; } }
    // 2) relic that fits, if affordable
    const ri = s.offers.artifacts.map((id, i) => [id, i]).filter(([id]) => id).sort((a, b) => Pol.relicRank(a[0]) - Pol.relicRank(b[0]));
    for (const [id, i] of ri) { const p = G.price(s, 'artifacts', id); if (s.gold >= p && G.packBag([...s.artifacts, id], s) && G.buy(s, 'artifacts', i)) { const before = s.gold; Pol.placeRelic(s, true); spend('relic', before - s.gold); acted = before !== s.gold; break; } }
    if (acted) continue;
    // 3) cards: buy only types already in deck (fusion/consistency) or strong pick
    const ci = s.offers.cards.map((id, i) => [id, i]).filter(([id]) => id && G.copies(s, id) < G.MAX_COPIES && G.copies(s, id) >= 1);
    for (const [id, i] of ci) { const p = G.price(s, 'cards', id); if (s.gold >= p && G.buy(s, 'cards', i)) { spend('card', p); acted = true; break; } }
    if (!acted) break;
  }
  // curses removal if any
  for (const c of s.cards.filter(Pol.isCurse)) { const p = G.price(s, 'remove', c.uid); if (s.gold >= p && G.shopService(s, 'remove', c.uid)) spend('removeCurse', p); }
  // Limpeza (remoção grátis): sem maldição para tirar, remove a carta de menor sinergia entre os personagens com menos de 3 cópias
  // (menos cópias, menor valor, sem upgrade), mantendo pelo menos 8 cartas no deck.
  if (G.price(s, 'remove', s.cards[0]?.uid) === 0 && s.cards.filter(c => !Pol.isCurse(c)).length > 8) {
    const cand = s.cards.filter(c => !Pol.isCurse(c) && c.level === 0 && G.copies(s, c.type) < 3)
      .sort((x, y) => (G.copies(s, x.type) * 10 + Pol.baseValue(x) / 10) - (G.copies(s, y.type) * 10 + Pol.baseValue(y) / 10));
    if (cand.length && G.shopService(s, 'remove', cand[0].uid)) spend('removeFree', 0);
  }
}

function fillSelection(s) {
  const ev = s.offers.content, id = s.offers.eventId, sel = ev.selection;
  const pick = (key, value) => { if (value !== undefined && value !== null) C.select(s, key, value); };
  const best = Pol.bestUpgradeTarget(s), worst = Pol.worstCard(s);
  pick('upgrade', best?.uid);
  pick('card', ['reflexos'].includes(id) ? best?.uid || worst?.uid : worst?.uid);
  const t1 = Pol.bestUpgradeTarget(s, [sel.card]); pick('target1', t1?.uid);
  const t2 = Pol.bestUpgradeTarget(s, [sel.card, t1?.uid]); pick('target2', t2?.uid);
  const rec = C.pickList(s, 'recruit'); if (rec.length) { const r1 = Pol.recruitPick(s, rec); pick('recruit', r1); pick('recruit2', Pol.recruitPick(s, rec.filter(x => x !== r1))); }
  const rr = C.pickList(s, 'rareRecruit'); if (rr.length) pick('rareRecruit', Pol.recruitPick(s, rr));
  const owned = C.pickList(s, 'relic'); if (owned.length) pick('relic', [...owned].sort((a, b) => Pol.relicRank(b) - Pol.relicRank(a))[0]);
  for (const k of ['rewardRelic', 'rareRelic']) { const l = C.pickList(s, k); if (l.length) pick(k, [...l].sort((a, b) => Pol.relicRank(a) - Pol.relicRank(b))[0]); }
  const fl = C.pickList(s, 'forgeRelic'); if (fl.length) pick('forgeRelic', [...fl].sort((a, b) => Pol.relicRank(a) - Pol.relicRank(b))[0]);
  const cu = C.pickList(s, 'curse'); if (cu.length) pick('curse', cu[0]);
}
function doEvent(s, pol, rec) {
  const id = s.offers.eventId; const entry = { id, act: A.act(s), layer: s.layer, gold: s.gold, choice: 'leave' };
  rec.events.push(entry);
  if (pol.events === 'decline' || !s.offers.content) return;
  fillSelection(s);
  const opts = C.options(s).filter(o => !C.reason(s, o));
  // 'safe': only options without random outcome or curse; 'risk': prefer the second (risky/free) option.
  const safeOf = o => !/%|Curse|Maldi|Fardo|Burden|Chains|Correntes|Exhaust|Exaust|Omen|Press/i.test(o.en + ' ' + o.pt);
  let choice = null;
  if (pol.events === 'safe') choice = opts.find(o => safeOf(o) && (o.cost || 0) <= s.gold);
  else if (pol.events === 'risk') choice = opts[opts.length - 1];
  else if (pol.events === 'first') choice = opts[0];
  if (!choice) return;
  const goldBefore = s.gold;
  if (C.accept(s, choice.code)) { entry.choice = choice.code; entry.cost = goldBefore - s.gold; }
}

function resolvePending(s, rec) {
  for (let k = 0; k < 10; k++) {
    if (s.pendingRelic) { Pol.placeRelic(s, process.env.GJ_NO_RELICS !== '1'); continue; }
    if (s.phase === 'eventReward' && s.eventPending) {
      const r = s.eventPending;
      if (r.relic && r.artifactOptions.length) { const id = [...r.artifactOptions].sort((a, b) => Pol.relicRank(a) - Pol.relicRank(b))[0]; if (G.claimEvent(s, 'relic', id)) { Pol.placeRelic(s, true); continue; } r.relic = false; }
      if (r.cards && r.cardOptions.length) { const id = Pol.recruitPick(s, r.cardOptions); if (id && G.claimEvent(s, 'card', id)) continue; }
      s.eventPending = null; s.phase = 'event'; continue;
    }
    break;
  }
}

/* Proposal decks: GJ_DECKS=path.json ({decks:[{id,counts,startRelic,order}]}) */
const CUSTOM = process.env.GJ_DECKS ? Object.fromEntries(JSON.parse(fs.readFileSync(process.env.GJ_DECKS, 'utf8')).decks.map(d => [d.id, d])) : {};
function playRun(deck, seed, pol, opt) {
  P.load(P.freshProfile()); P.completeTutorial();
  // ENDGAME (v65, 22/11): trava de mapas da Review R3. Premissa do endgame = 3 mapas liberados (GJ_MAPS para mudar).
  if ('mapsUnlocked' in P.profile) P.profile.mapsUnlocked = Number(process.env.GJ_MAPS || 3);
  // 1ª vitória já obtida (GJ_WINS): o endgame começa depois dela; usado pelo fator de mapa por marco (teste de 23/11).
  if (process.env.GJ_WINS) { P.profile.stats ??= {}; P.profile.stats.wins = Number(process.env.GJ_WINS); }
  const prof = Tree.profile(); prof.unlocked = [...(Array.isArray(pol.tree) ? pol.tree : treePreset(pol.tree) || [])];
  // level model (game_p5+): banked XP = given career XP, or exactly the cost of the preset (no free points)
  if (Tree.level) prof.totalXp = pol.treeXp ?? prof.unlocked.reduce((t, id) => t + TreeData.by[id].cost, 0);
  // ENDGAME (22/11): escada por blocos. --blocks "a,b,c|d,e,f|..." --level N: blocos anteriores inteiros + sorteio (por seed) dentro do bloco atual,
  // representando o jogador que não sabe quanto cada desafio pesa.
  if (pol.blocks && pol.level) { const r = G.rng((seed ^ 0xb10c5) >>> 0), sel = []; let left = pol.level;
    for (const b of pol.blocks) { if (left <= 0) break; const pick = [...b]; for (let i = pick.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [pick[i], pick[j]] = [pick[j], pick[i]]; }
      sel.push(...pick.slice(0, Math.min(left, b.length))); left -= b.length; }
    pol = { ...pol, challenges: sel }; }
  // ENDGAME (23/11): vantagens por blocos. --advblocks "a,b,c|..." com --level N: N − 1 vantagens (1 Insígnia por nível vencido),
  // blocos anteriores inteiros + sorteio (por seed) dentro do bloco atual.
  if (pol.advBlocks && pol.level) { const r = G.rng((seed ^ 0xad7b1) >>> 0), sel = []; let left = pol.level - 1;
    for (const b of pol.advBlocks) { if (left <= 0) break; const pick = [...b]; for (let i = pick.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [pick[i], pick[j]] = [pick[j], pick[i]]; }
      sel.push(...pick.slice(0, Math.min(left, b.length))); left -= b.length; }
    pol = { ...pol, advantages: sel.join(',') || null }; }
  if (E.CH) { const pc = E.CH.profile(); pc.unlocked = !!pol.challenges; pc.available = E.CH.MAX_LEVEL; pc.selected = [...(pol.challenges || [])]; }
  if (E.AD) { const ids = !pol.advantages ? [] : pol.advantages === 'all' ? E.AD.LIST.map(a => a.id) : String(pol.advantages).split(',').filter(Boolean); P.profile.advantages = [...ids]; }
  const custom = CUSTOM[deck];
  const s = G.fresh(custom ? 'vanguard' : deck, seed);
  if (custom) { // proposal deck (testing): same fresh run, cards and starting relic replaced; its order is considered unlocked
    s.cards = []; s.serial = 0; s.deck = deck;
    for (const [type, n] of Object.entries(custom.counts)) for (let i = 0; i < n; i++) G.newCard(s, type);
    s.artifacts = [custom.startRelic]; s.reserve = []; s.bag = null; G.ensureBag(s);
    if (custom.order === 'blackfang') s.blackfangAvailable = true; if (custom.order === 'dawncrest') s.dawncrestAvailable = true;
  }

  const rnd = G.rng(seed ^ 0x5eed);
  const rec = { deck, seed, policy: pol, fights: [], events: [], spent: {}, goldIn: 0, nodes: [], treeBought: [], result: null };
  rec._d0 = (P.profile && P.profile.diamonds) || 0; // diamantes (01/12): saldo do perfil no início da run
  // RELÍQUIAS (Carlos 08/11, só medição): GJ_NO_RELICS=1 joga sem relíquias; GJ_FORCE_RELIC=id começa com a relíquia equipada; GJ_START_GOLD=n ouro extra no início
  if (process.env.GJ_NO_RELICS === '1') { s.artifacts = []; s.reserve = []; s.bag = null; G.ensureBag(s); }
  if (process.env.GJ_FORCE_RELIC && !s.artifacts.includes(process.env.GJ_FORCE_RELIC)) { const F = process.env.GJ_FORCE_RELIC, items = G.packBag([...s.artifacts, F], s);
    s.artifacts.push(F); if (items && G.commitBag(s, [...items, ...(s.reserve || []).map(id => ({ id, x: null, y: null, rotation: 0 }))])) rec.forcedRelic = F; else { s.artifacts.pop(); rec.forcedRelic = 'nao-coube:' + F; } }
  if (process.env.GJ_START_GOLD) s.gold += Number(process.env.GJ_START_GOLD);
  let lastGold = s.gold, steps = 0;
  const trackGold = () => { if (s.gold > lastGold) rec.goldIn += s.gold - lastGold; lastGold = s.gold; };
  // Captain's Standard (Carlos 08/11): o jogador escolhe a unidade vinculada; o simulador escolhe a de maior custo (melhor caso)
  const standard = () => { if (!s.artifacts.includes('captain_standard') || !C?.setStandard || s.phase === 'battle') return; const st = C.state?.(s); if (st?.standard && s.cards.some(c => c.uid === st.standard)) return;
    const u = s.cards.filter(c => G.BY[c.type] && G.BY[c.type].kind !== 'curse' && (G.BY[c.type].hp || 0) > 0).sort((a, b) => (G.BY[b.type].cost - G.BY[a.type].cost) || (b.level - a.level))[0]; if (u) C.setStandard(s, u.uid); };
  while (steps++ < 2000) {
    trackGold(); standard();
    if (s.pendingRelic || s.phase === 'eventReward') { resolvePending(s, rec); trackGold(); continue; }
    switch (s.phase) {
      case 'map': {
        const nodes = G.available(s); if (!nodes.length) { rec.result = 'stuck-map'; return finalize(s, rec); }
        const n = Pol.chooseNode(s, nodes, pol, rnd); rec.nodes.push(A.act(s) + ':' + n.type + (n.campaign ? '/' + n.campaign : ''));
        if (process.env.GJ_BOSS_LAB && n.type === 'boss') bossLab(s, n, pol, rec, opt.dt);
        if (!G.enter(s, n.id)) { rec.result = 'enter-failed'; return finalize(s, rec); }
        if (E.AD && s.adv) { // advantages that need a player choice
          const tw = E.AD.twinOptions?.(s) || []; if (tw.length) { const t = Pol.recruitPick(s, tw) || tw[0]; E.AD.twin(s, t); }
          for (let g = 0; g < 4; g++) { const ft = E.CH?.forcedTwinOptions?.(s) || []; if (!ft.length) break; const t2 = Pol.recruitPick(s, ft) || ft[0]; if (!E.CH.forcedTwin(s, t2)) break; }
          const po = E.AD.plannedOptions?.(s) || []; if (po.length) { const key = Pol.bestUpgradeTarget(s)?.type; E.AD.choosePlanned(s, po.includes(key) ? key : po[0]); } // key card: most copies and value
          const so = E.AD.startRelicOptions?.(s) || []; if (so.length) { const best = [...so].sort((x, y) => Pol.relicRank(x) - Pol.relicRank(y))[0]; if (Pol.relicRank(best) < Pol.relicRank(s.artifacts[0])) E.AD.chooseStartRelic(s, best); s.adv.startOffers = []; }
        }
        break;
      }
      case 'prep': playFight(s, pol, rec, opt.dt); break;
      case 'encounterWin': G.leave(s); break;
      case 'recruit': { if (E.AD?.canRerollRecruit?.(s) && !s.offers.some(id => G.copies(s, id) >= 1)) { E.AD.rerollRecruit(s); rec.eyeRecruit = (rec.eyeRecruit || 0) + 1; } const id = Pol.recruitPick(s, s.offers); if (!id || !G.recruit(s, id)) G.leave(s); break; }
      case 'upgrade': { const c = Pol.bestUpgradeTarget(s); if (!c || !G.upgrade(s, c.uid)) G.skipUpgrade(s); else if (s.phase === 'upgrade') G.leave(s); break; }
      case 'relic': { rec.relicOffers = (rec.relicOffers || 0) + 1; if (process.env.GJ_NO_RELICS === '1') { G.leave(s); break; } if (!s.offers.some(id => G.packBag([...s.artifacts, id], s))) rec.relicNoFit = (rec.relicNoFit || 0) + 1; if (E.AD?.canReroll(s) && (process.env.GJ_EYE_POLICY === 'strict' ? (!s.offers.some(id => G.packBag([...s.artifacts, id], s)) || Math.min(...s.offers.map(Pol.relicRank)) > 14) : Math.min(...s.offers.map(Pol.relicRank)) > 10)) E.AD.rerollRelic(s); const ids = [...s.offers].sort((a, b) => Pol.relicRank(a) - Pol.relicRank(b)); const fit = ids.find(id => G.packBag([...s.artifacts, id], s)); if (fit && G.claimRelic(s, fit) !== false) { Pol.placeRelic(s, true); if (s.phase === 'relic') G.leave(s); } else G.leave(s); break; }
      case 'shop': (rec.shopOffers ??= []).push([s.offers.cards.length, s.offers.artifacts.length]); doShop(s, pol, rec); G.leave(s); break;
      case 'event': {
        const nodeId = s.current?.id ?? ('L' + s.layer);
        if (s.offers && !s.offers.resolved && !rec.events.some(e => e.node === nodeId)) { doEvent(s, pol, rec); rec.events.at(-1).node = nodeId; if (s.phase !== 'event') break; }
        // Multi-stage events (e.g. Arena after the first win): choose the option without risk / the first one, then leave.
        for (let k = 0; k < 3 && s.phase === 'event' && s.offers?.content && !s.offers.resolved && s.offers.content.stage && s.offers.content.stage !== 'choice'; k++) {
          const opts = C.options(s).filter(o => !C.reason(s, o)); const safe = opts.find(o => !/Risk|Arrisc|Defeat|Derrota/i.test(o.en + ' ' + (o.pt || ''))) || opts[0];
          if (!safe || !C.accept(s, safe.code)) break; if (s.phase !== 'event') break;
        }
        if (s.phase !== 'event') break;
        if (!G.leave(s)) { rec.result = 'event-stuck'; rec.stuck = { eventId: s.offers?.eventId, resolved: s.offers?.resolved, stage: s.offers?.content?.stage, pending: !!s.pendingRelic, eventPending: !!s.eventPending, phase: s.phase, outcome: s.offers?.outcome, text: s.offers?.text }; return finalize(s, rec); }
        break;
      }
      case 'tree': {
        const tw0 = Tree.ensure(s), win0 = { act: A.act(s), kind: tw0?.session?.kind || 'boss', xp: tw0?.xp || 0, n0: rec.treeBought.length }; // R3: per-window log
        let bought = true; while (bought) { bought = false; for (const id of TREE_BUY_ORDER) if (Tree.buy(s, id)) { rec.treeBought.push(id); bought = true; break; }
          // career mode (--treebuy all): after the fixed order, keep buying the cheapest connected node (combat branches first)
          if (!bought && pol.treeBuy === 'all') { const t = Tree.ensure(s), have = Tree.profile().unlocked;
            const cand = TreeData.nodes.filter(n => !have.includes(n.id) && Tree.connected(n.id) && n.cost <= (Tree.available ? Tree.available(s) : t.xp)).sort((x, y) => x.cost - y.cost || (x.category === 'expedition') - (y.category === 'expedition'));
            if (cand.length && Tree.buy(s, cand[0].id)) { rec.treeBought.push(cand[0].id); bought = true; } } }
        rec.xpLeft = (rec.xpLeft || 0) + (Tree.ensure(s)?.xp || 0);
        win0.left = Tree.ensure(s)?.xp || 0; win0.bought = rec.treeBought.slice(win0.n0); delete win0.n0; (rec.windows ??= []).push(win0);
        Tree.continueRun(s); break;
      }
      case 'actComplete': if (!A.advance(s)) { rec.result = 'act-stuck'; return finalize(s, rec); } break;
      case 'victory': rec.result = 'victory'; return finalize(s, rec);
      case 'defeat': rec.result = 'defeat'; return finalize(s, rec);
      default: rec.result = 'unknown-phase:' + s.phase; return finalize(s, rec);
    }
  }
  rec.result = 'step-limit'; return finalize(s, rec);
}

/* BOSS LAB (GJ_BOSS_LAB=1, round 3): at each map boss, the SAME player state (deck, tree, cards, relics, gold) fights every
 * candidate order boss of that map from a copy of the run; the real run then continues with its own boss. Paired comparison.
 * Candidates: every regular Ironbound / Blackfang / Dawncrest leader; on map 3 also the True Bosses of those orders.
 * The global profile is restored after each copy. Raids (Titans) are not included (persistent-HP system). */
function bossLab(s, node, pol, rec, dt) {
  const B = globalThis.JourneyBosses, data = globalThis.JourneyIronboundData || {}, act = A.act(s);
  const ib = Object.keys(data).filter(id => data[id].order === 'ironbound' && !data[id].true);
  const cands = [...ib.map(id => ['ironbound', id, false]), ...['goblin', 'troll', 'orc'].map(id => ['blackfang', id, false]), ...['meowri', 'centaur', 'highelf', 'forestelf'].map(id => ['dawncrest', id, false])];
  if (act === 3) cands.push(['ironbound', 'ib_wayfarer', true], ['blackfang', 'darkelf', true], ['dawncrest', 'fairy', true]);
  if (process.env.GJ_LAB_ONLY) { const keep = process.env.GJ_LAB_ONLY.split(','); for (let i = cands.length - 1; i >= 0; i--) if (!keep.includes(cands[i][1])) cands.splice(i, 1); }
  const prof = JSON.stringify(P.profile), out = (rec.bossLab ??= []);
  for (const [order, id, isTrue] of cands) {
    const c = structuredClone(s), r = c.campaignRoute ??= {};
    r.monsterNodes = []; r.defeatedForces = order === 'blackfang' ? ['lab1', 'lab2'] : []; r.dawncrestForces = order === 'dawncrest' ? ['lab1', 'lab2'] : [];
    const j = A.ensure(c); if (act === 3) j.history = j.history.map((h, i) => ({ ...h, order: isTrue || i === 0 ? order : (order === 'ironbound' ? 'blackfang' : 'ironbound') }));
    const cn = c.map[node.layer].find(v => v.id === node.id); delete cn.campaign; delete cn.forceId; delete cn.trueBoss; cn.bossId = id; delete c.bossEncounter;
    let res = 'error';
    try {
      if (G.enter(c, cn.id) && c.phase === 'prep') {
        const got = c.bossEncounter?.id;
        const f = { fights: [] }; playFight(c, pol, f, dt);
        res = got !== id ? 'mismatch:' + got : (['victory', 'actComplete'].includes(c.phase) || (c.phase === 'tree' && Tree.ensure(c)?.session?.kind !== 'defeat')) ? 'win' : c.phase === 'defeat' ? 'loss' : 'other:' + c.phase + ':' + (c.bossEncounter?.form || '');
      }
    } catch (e) { res = 'error:' + e.message.slice(0, 60); }
    const back = JSON.parse(prof); for (const k of Object.keys(P.profile)) delete P.profile[k]; Object.assign(P.profile, back);
    out.push({ act, order, id, trueBoss: isTrue, res, score: c.score ? [...c.score] : null, form: c.bossEncounter?.form || null });
  }
}
function finalize(s, rec) {
  { // diamantes (01/12): fórmula do jogo (game-0 earned: nós completados/2 + elites + 3×bosses + bônus) e o que a árvore converteu em diamantes
    const m = s.meta, won = rec.fights.filter(f => f.result === 'win' && !f.event);
    const run = m ? Math.floor((m.completed?.length || 0) / 2) + (m.elites || 0) + 3 * (m.bosses || 0) + (m.bonusDiamonds || 0)
      : Math.floor(rec.nodes.length / 2) + won.filter(f => f.type === 'elite').length + 3 * won.filter(f => f.type === 'boss').length;
    rec.diamonds = { run, perfil: ((P.profile && P.profile.diamonds) || 0) - (rec._d0 || 0), fonte: m ? 'meta' : 'registro' }; }
  if (s.challenges) { rec.challenges = s.challenges; rec.challengeLevel = s.challengeLevel; rec.insignia = s.meta?.insignia || 0; }
  if (s.lgLost) rec.lgLost = s.lgLost; if (s.crCurses) rec.crCurses = s.crCurses; if (s.adv) rec.advUse = { second: s.adv.second ? 1 : 0, trophies: s.adv.trophies?.length || 0, clean: s.adv.clean || 0, flex: Object.keys(s.adv.flex || {}).length, cleanse: s.adv.cleanse?.length || 0 };
  if (Tree.level) { rec.treeXp = Tree.profile().totalXp; rec.treeLevel = Tree.level(); }
  { const t = Tree.ensure?.(s); if (t?.earned) { const xa = [0, 0, 0], xb = [0, 0, 0]; // round 3: XP earned per map (fights / boss), from the engine's own award keys
      for (const k of t.earned) { const [a, id] = String(k).split(':'), i = Number(a) - 1; if (!(i >= 0 && i < 3)) continue; const isBoss = /boss/.test(id);
        const node = Tree.kindOf ? (s.map || []).flat().find(n => n.id === id) : null; // R3: kind-weighted XP (map nodes of the current act only)
        (isBoss ? xb : xa)[i] += Tree.kindOf && node && i + 1 === A.act(s) ? Tree.xpFor(i + 1, Tree.kindOf(node)) : Tree.xpFor(i + 1, isBoss); }
      rec.xpFight = xa; rec.xpBoss = xb; rec.xpLostAtEnd = t.xp || 0;
      if (Tree.kindOf) rec.xpR3 = { earned: t.gain || 0, spent: rec.treeBought.reduce((x, id) => x + TreeData.by[id].cost, 0), lost: t.lost || 0 }; } }
  rec.act = A.act(s); rec.layer = s.layer; rec.goldEnd = s.gold; rec.mapBattles = s.mapBattles;
  rec.cards = s.cards.length; rec.levels = [0, 1, 2].map(l => s.cards.filter(c => c.level === l && !Pol.isCurse(c)).length); rec.curses = s.cards.filter(Pol.isCurse).length;
  rec.relics = [...s.artifacts]; rec.reserve = [...(s.reserve || [])];
  rec.wins = rec.fights.filter(f => f.result === 'win' && !f.event).length;
  const last = rec.fights.at(-1); rec.deathAt = rec.result === 'defeat' && last ? { act: last.act, layer: last.layer, type: last.type, campaign: last.campaign, raid: last.raid, force: last.force, event: last.event } : null;
  return rec;
}

if (require.main === module) {
  const opt = args(), pol = { challenges: opt.challenges, advantages: opt.advantages, prep: opt.prep, route: opt.route, events: opt.events, tree: opt.tree, shop: opt.shop, order: opt.order, forcewin: opt.forcewin, treeBuy: opt.treebuy, blocks: opt.blocks, level: opt.level, advBlocks: opt.advBlocks };
  const out = opt.out ? fs.createWriteStream(opt.out) : null;
  const t0 = Date.now();
  for (const deck of opt.decks) for (const seed of opt.seeds) {
    const t = Date.now(); const r = playRun(deck, seed, pol, opt); r.ms = Date.now() - t;
    const line = JSON.stringify(r);
    if (out) out.write(line + '\n');
    console.log([deck, seed, r.result, 'act' + r.act, 'L' + r.layer, 'wins=' + r.wins, 'gold+' + r.goldIn, 'lv=' + r.levels.join('/'), 'relics=' + r.relics.length, r.deathAt ? 'died:' + [r.deathAt.type, r.deathAt.campaign || '', r.deathAt.raid || r.deathAt.force || ''].join('/') : '', r.ms + 'ms'].join(' '));
  }
  if (out) out.end();
  console.error('total', ((Date.now() - t0) / 1000).toFixed(1) + 's');
}
module.exports = { playRun, TREE_PRESETS, treePreset, allocate, allocateNodes };
