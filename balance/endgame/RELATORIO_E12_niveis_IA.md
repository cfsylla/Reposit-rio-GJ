# E12/E13/E14: níveis de IA inimiga (29–30/11/2026)

Teste só na cópia `game_v65_teste` (`dist/ai-levels.js` e ganchos em `game-0.js`).

**Nível da IA** = mapa + degrau do tipo de luta (simples 0, elite 1, ordem 2, boss 3), no máximo 4:
- **nível 1:** como hoje;
- **nível 2:** joga por traits;
- **nível 3:** + posicionamento reativo (lê o tabuleiro do jogador da rodada anterior);
- **nível 4:** + renova a mão (1 de energia, até 2 por rodada).

Fatores e barreiras sem mudança. Com a IA desligada, o resultado reproduz o antigo (12 de 12 runs idênticas).

## Endgame: vitória por faixa de níveis

| Níveis | IA de hoje | IA nova | Diferença |
|---|---|---|---|
| 1–3 | 32% | 34% | +2 |
| 4–6 | 31% | 34% | +3 |
| 7–9 | 23% | 24% | +1 |
| 10–12 | 26% | 30% | +4 |
| 13–15 | 45% | 55% | +10 |
| 16–18 | 37% | 42% | +5 |
| **Média** | 32% | 36% | +4 |

Por nível: 1: 26→28, 2: 37→40, 3: 34→35, 4: 25→38, 5: 32→31, 6: 37→33, 7: 21→21, 8: 27→29, 9: 21→21, 10: 18→19, 11: 25→29, 12: 36→43, 13: 45→55, 14: 48→56, 15: 41→54, 16: 44→44, 17: 34→41, 18: 32→41

## Endgame: onde morre (% das runs)

| Local | IA de hoje | IA nova |
|---|---|---|
| mapa 1 battle | 0.3% | 0.3% |
| mapa 1 boss | 2.6% | 2.0% |
| mapa 1 elite | 11.5% | 10.3% |
| mapa 1 raid | 0.1% | 0.1% |
| mapa 2 battle | 5.9% | 4.3% |
| mapa 2 boss | 4.0% | 3.6% |
| mapa 2 elite | 16.4% | 16.1% |
| mapa 2 raid | 0.1% | 0.1% |
| mapa 3 battle | 8.8% | 6.4% |
| mapa 3 boss | 6.3% | 6.8% |
| mapa 3 elite | 11.4% | 13.0% |
| mapa 3 raid | 0.1% | 0.3% |

## Jogo base

| Situação | Nós | IA de hoje | IA nova | Diferença |
|---|---|---|---|---|
| 1 mapa: vence o boss do mapa 1 | 0 | 15% | 15% | +0 |
| 1 mapa: vence o boss do mapa 1 | 5 | 54% | 53% | -1 |
| 2 mapas: vence o boss do mapa 2 | 5 | 12% | 11% | -1 |
| 2 mapas: vence o boss do mapa 2 | 10 | 33% | 36% | +3 |
| 2 mapas: vence o boss do mapa 2 | 15 | 57% | 62% | +5 |
| 3 mapas: vence a run | 5 | 2% | 1% | -1 |
| 3 mapas: vence a run | 10 | 5% | 8% | +2 |
| 3 mapas: vence a run | 15 | 18% | 20% | +2 |

## Escada por tipo: Jogo base, 3 mapas, 15 nós (confronto perdido %, hoje → IA nova; entre parênteses, rodadas perdidas)

| Tipo | Mapa 1 | Mapa 2 | Mapa 3 |
|---|---|---|---|
| Simples | 0.0 → 0.0 (1→1) | 1.2 → 1.2 (5→4) | 1.1 → 1.0 (5→5) |
| Elite | 1.3 → 1.3 (3→3) | 1.7 → 1.7 (4→7) | 4.1 → 6.1 (8→9) |
| Ordem | 0.3 → 0.0 (2→3) | 8.7 → 5.3 (15→12) | 16.5 → 13.6 (22→17) |
| Boss | 3.0 → 5.1 (21→20) | 21.8 → 18.6 (35→34) | 58.7 → 58.6 (65→62) |

## Escada por tipo: Endgame, todos os níveis (confronto perdido %, hoje → IA nova; entre parênteses, rodadas perdidas)

| Tipo | Mapa 1 | Mapa 2 | Mapa 3 |
|---|---|---|---|
| Simples | 0.1 → 0.1 (0→0) | 1.5 → 1.1 (4→3) | 3.1 → 2.1 (7→6) |
| Elite | 3.1 → 3.0 (7→7) | 5.1 → 4.4 (10→9) | 6.1 → 6.1 (11→12) |
| Ordem | 4.0 → 3.1 (9→8) | 9.2 → 9.5 (16→17) | 17.6 → 18.6 (24→25) |
| Boss | 2.9 → 2.3 (15→14) | 6.3 → 5.4 (18→17) | 16.4 → 15.7 (39→39) |

## E14: cada parte separada (jogo base, 3 mapas, 15 nós, 240 runs cada)

| Versão | Vence a run | Ordem perdida | Boss perdido (mapas 1/2/3) |
|---|---|---|---|
| IA de hoje | 17,9% | 5,6% | 3,0 / 21,8 / 58,7 |
| Só traits | 16,2% | 6,0% | 3,0 / 23,9 / 58,5 |
| Traits + posicionamento | 15,8% | 4,6% | 5,1 / 19,7 / 62,4 |
| Traits + renovação | 15,8% | 5,6% | 2,6 / 21,4 / 62,0 |
| Tudo | 20,0% | 4,1% | 5,1 / 18,6 / 58,6 |

Margem de erro: cerca de ±5 pontos na vitória.

## Leitura

- **Nenhuma parte muda o resultado além do ruído.** No endgame, a média foi de 32% para 36%. No base, todas as diferenças ficam dentro de ±5 pontos.
- **Neste motor, a decisão da IA pesa pouco.** O combate é decidido pela força e pela composição das unidades:
  - as unidades andam até o alvo mais próximo, então a coluna inicial importa pouco;
  - com mão de 4 cartas e energia limitada, a IA tem poucas escolhas reais por rodada;
  - os decks de batalha simples já são temáticos, então escolher por trait muda pouco o time final.
- **A diferença humano × simulador está do lado do jogador**, não da IA inimiga. O humano monta deck, rota e mão melhor; a IA inimiga mais esperta não fecha essa diferença.
