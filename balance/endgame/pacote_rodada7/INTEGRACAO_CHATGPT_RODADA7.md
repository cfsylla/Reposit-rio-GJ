# Endgame: ajuste de dificuldade (rodada 7) — especificação para o ChatGPT

**Versão:** 03/12/2026.
**Base:** pacote do endgame de 23/11 (`balance/endgame/pacote_endgame/INTEGRACAO_CHATGPT_ENDGAME.md`).
**Aprovação:** valores aprovados por Carlos.

Este documento muda **só a força dos inimigos no endgame**. Desafios, vantagens, blocos e interface continuam como no pacote de 23/11.

**Por que mudar:**
- **Endgame fácil demais.** Com a escala de +1% por desafio, os decks prontos venciam cerca de 31 em cada 100 runs e os decks de jogador cerca de 43. O melhor deck meta passava de 90.
- **Escada de mapas fraca.** O mapa 1 ficava quase sem risco.
- **Elite mais perigosa que o boss.** Em vários mapas, o jogador perdia mais para a elite do que para o boss.
- **Fim fácil.** O endgame amolecia nos níveis altos.

---

## 1. O que muda

Tudo abaixo vale **só no endgame**, ou seja, quando a run tem **pelo menos 1 desafio ativo**. Sem desafio (jogo base, treino, replay do tutorial), nada muda: o fator é 1.

A força dos inimigos (vida, ataque e defesa) passa a ser multiplicada por **quatro fatores**, em vez de um.

### 1.1 Escala por desafio: de +1% para +0,5%
- **Antes:** `1 + 0,01 × n`.
- **Agora:** `1 + 0,005 × n`.
- `n` é o número de desafios ativos na run, que é igual ao nível do endgame. No nível 18, a escala vai a +9%.

### 1.2 Fator por mapa (novo)
O fator depende do mapa (ato) em que a luta acontece:
- **mapa 1:** ×1,10;
- **mapa 2:** ×1,12;
- **mapa 3:** ×1,15.

O mapa é o ato atual da run (`JourneyActs.act(s)`, de 1 a 3).

### 1.3 Boss mais forte (novo)
- **Bosses:** ×1,025, ou seja, +2,5%.
- **Elites e lutas comuns:** ×1, sem mudança. A elite fica **exatamente** como está.
- **Critério de boss:** o nó atual da run é do tipo boss (`s.current.type === 'boss'`).

### 1.4 Reforço do fim do endgame (novo)
- **Do 12º desafio em diante:** soma +1% por desafio acima do 11º.
- **Fórmula:** `1 + 0,01 × max(0, n − 11)`.
- **Níveis 1 a 11:** ×1.
- **Nível 12:** ×1,01.
- **Nível 18:** ×1,07.

### 1.5 Fórmula final

```
fator = (1 + 0,005 × n) × mapa[ato] × (boss ? 1,025 : 1) × (1 + 0,01 × max(0, n − 11))
mapa = [1,10 ; 1,12 ; 1,15]
n = nº de desafios ativos (0 → fator = 1, sem nenhum dos termos acima)
```

---

## 2. Onde aplicar

O fator vai nos **mesmos dois pontos** em que hoje entra a escala de +1% por desafio (ver o pacote de 23/11, seção 1.1).

1. **`JourneyChallenges.enemyStats`** (inimigos fora das raids):
   - multiplica **vida, ataque e defesa**;
   - **Inimigos Fortalecidos** continua multiplicado pelo fator, como já era com a escala.
2. **Fator da raid** (`JourneyRaid.initialize`), que cobre as raids, os Titãs e a 2ª forma do True Boss:
   - multiplica **vida, dano e lacaios**;
   - **a defesa não muda nas raids**, como antes.

**Mapa e boss dentro das raids:**
- o fator do mapa usa o ato atual;
- o reforço do boss vale quando o nó atual da run é do tipo boss, pelo mesmo critério da seção 1.3.

**Telemetria do save:** manter a fonte `challenge:globalScale` com o **fator final**, ou seja, os quatro termos multiplicados.

### Implementação de referência

Ela está na cópia de teste, em `game_v65_teste/dist/challenges-endgame.js`. A versão limpa, só com o que entra no jogo, é esta:

```js
const DEF = { globalScale: .005, mapBoost: [1.10, 1.12, 1.15], bossBoost: 1.025, lateScale: .01, lateFrom: 11 /* ... demais valores do pacote de 23/11 ... */ };

const count  = s => (s && !s.training && !s.tutorialReplay && Array.isArray(s.challenges)) ? s.challenges.length : 0;
const actOf  = s => Math.max(1, Math.min(3, (A?.act ? A.act(s) : 1) || 1));
const factor = s => {
  const n = count(s);
  if (!n) return 1;
  const scale = 1 + TUNE.globalScale * n;
  const map   = TUNE.mapBoost[actOf(s) - 1];
  const boss  = s.current?.type === 'boss' ? TUNE.bossBoost : 1;
  const late  = 1 + TUNE.lateScale * Math.max(0, n - TUNE.lateFrom);
  return scale * map * boss * late;
};
// enemyStats: st.hp *= k; st.atk *= k; st.defense *= k   (k = factor(s))
// raid:       scale.hp *= k; scale.damage *= k; scale.minions = (scale.minions || 1) * k
```

**Campos que não entram no jogo:** na cópia de teste, `challenges-endgame.js` também tem `eliteBoost`, `bossMap`, `levelK`, `globalCap` e `scaleLevel`. São campos só de medição e **não devem ser levados**. Com os valores acima, eles ficam neutros.

---

## 3. Valores para conferir (testes)

Fator final, de vida, ataque e defesa, nos mapas 1 / 2 / 3:

| Nível (n) | Comum ou elite | Boss | Pacote de 23/11 (todos) |
|---|---|---|---|
| 0 (sem desafio) | 1 / 1 / 1 | 1 / 1 / 1 | 1 |
| 1 | 1,1055 / 1,1256 / 1,1557 | 1,1331 / 1,1537 / 1,1846 | 1,01 |
| 6 | 1,1330 / 1,1536 / 1,1845 | 1,1613 / 1,1824 / 1,2141 | 1,06 |
| 11 | 1,1605 / 1,1816 / 1,2132 | 1,1895 / 1,2111 / 1,2436 | 1,11 |
| 12 | 1,1777 / 1,1991 / 1,2312 | 1,2071 / 1,2290 / 1,2620 | 1,12 |
| 15 | 1,2298 / 1,2522 / 1,2857 | 1,2605 / 1,2835 / 1,3178 | 1,15 |
| 18 | 1,2829 / 1,3063 / 1,3412 | 1,3150 / 1,3389 / 1,3748 | 1,18 |

**Testes sugeridos:**
- **Sem desafio:** o fator é 1 em todo nó. O jogo base não pode mudar.
- **Nível 1, luta comum no mapa 1:** 1,1055. **Boss do mapa 3:** 1,1846.
- **Nível 18, elite no mapa 2:** 1,3063. A elite é igual à luta comum.
- **Raid com desafio:** vida e dano multiplicados pelo fator; defesa sem mudança.
- **Inimigos Fortalecidos no nível 1, luta comum do mapa 1:**
  - vida 1,10 × 1,1055 = 1,2161;
  - ataque 1,08 × 1,1055 = 1,1939.

---

## 4. Resultado no simulador (para referência)

**Como foi medido:** endgame completo, com 24 decks prontos e 12 decks montados (6 de jogador e 6 meta). Foram 18 níveis e 15 seeds por deck em cada nível.

**O jogo base** (sem desafios) ficou **idêntico**: fator 1, conferido luta a luta.

**Vitórias:**
- **Decks prontos:** a média caiu de cerca de 31 para cerca de 9 vitórias em cada 100 runs.
- **Decks de jogador:** caíram de cerca de 43 para cerca de 22 em cada 100.
- **Melhor deck meta:** caiu de cerca de 90 para cerca de 66 em cada 100.

**Escada de dificuldade:**
- o mapa 1 continua o mais fácil e o mapa 3 o mais difícil, em todas as faixas de nível;
- o boss do mapa 3 é o mais duro.

**Boss contra elite:**
- **Níveis 1 a 6:** o boss passou a ser mais perigoso que a elite em todos os mapas.
- **Níveis 7 a 18:** ainda há empate no mapa 1, e no mapa 2 a elite segue um pouco mais perigosa. Isso já acontecia antes e fica para ajuste futuro.

**Fim do endgame:**
- **Níveis 17 e 18:** voltaram a ficar duros, com 7 a 8 vitórias dos prontos em cada 100.
- **Níveis 12 a 15:** ainda ficam mais fáceis que os anteriores. Os prontos vencem de 16 a 21 em cada 100, contra 3 a 8 nos níveis antes do 12. Também fica para ajuste futuro.

**Escolha do Carlos:** ele preferiu esta versão, mais difícil e um pouco abaixo das metas de vitória, a versões mais fáceis.

**Arquivos de medição** (repositório de balanceamento):
- `balance/calibracao/otimizar7.py`, `validar7.py` e `analise7.txt`;
- dados em `balance/out/r6/R7`.
