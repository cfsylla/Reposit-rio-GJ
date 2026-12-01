# Etapa 7, 3ª rodada: C ajustada, escala por desafio com teto, decks custom e carreira (01/12/2026)

Nada foi alterado no jogo real. Tudo rodou na cópia de teste (`game_v65_teste`). Nada foi enviado ao ChatGPT.

## 1. Resumo

1. **Com os 24 decks prontos, o endgame da C ajustada fica quase impossível a partir do nível 7** (≤ 2% de vitória), com qualquer escala. A escala por desafio não é a causa: mesmo sem ela, a média é de 9%.
2. **Os decks custom são de 6 a 10 vezes mais fortes que os prontos.** Na C ajustada com escala cheia, os 6 custom vencem de 33% a 50% (média dos 18 níveis), contra 5% dos prontos. O endgame da C ajustada é jogável com deck custom e quase impossível com deck pronto.
3. **Teto da escala: recomendo teto 6.** A escala soma 1% por desafio até 6 desafios (6%) e para aí. Com ele, a média dos decks custom fica ≥ 24% em todos os níveis (escala cheia: cai a 4% no nível 18).
4. **A 1ª vitória chega antes na C ajustada:** run 12 (≈ 5 h de jogo, 20 nós) contra a run 16 (≈ 6 h, 21 nós) de hoje. Nesse momento o jogador acumulou cerca de 400 💎, o preço de um deck custom forte (260–440).
5. **Problemas que continuam:**
   - as batalhas simples quase nunca matam (1% das mortes no jogo base);
   - no endgame com deck pronto, 75% das runs morrem no mapa 1, porque o boss do mapa 1 vence 46% das lutas.
6. **Herói com a regra nova (1 cópia):** ganho pequeno, de +3 a +6 pontos, dentro da margem. O deck com 16 heróis é o mais forte de todos (73% sem escala, 50% com escala cheia).

## 2. O que rodou

| Bloco | Configuração | Amostra |
|---|---|---|
| Alavanca 7 | Boss do mapa 1 × b1; escolhido o maior b1 em que o boss do mapa 1 derruba menos que o do mapa 2 | **b1 = 0,9** |
| Jogo base | Hoje e C ajustada · 8 grupos | 24 decks × 24 seeds = 576 runs por grupo |
| Endgame | C ajustada × 5 escalas (sem, teto 3, teto 6, teto 9, cheia) · 18 níveis; hoje com escala cheia | 24 prontos + 6 custom + 2 com regra de 1 herói, 15 seeds |
| Carreira | Hoje e C ajustada | 24 decks × 2 carreiras × 40 runs |
| Diamantes | Ganho de diamantes do perfil em cada run simulada (fórmula do jogo + marcos + XP de árvore convertido) | Todas as runs acima |

## 3. Jogo base (% de vitória, 576 runs por grupo, ±4)

| Grupo | Hoje | C ajustada |
|---|---|---|
| 1 mapa, 0 nós | 15 | **31** |
| 1 mapa, 5 nós | 52 | 55 |
| 2 mapas, 5 nós | 12 | 12 |
| 2 mapas, 10 nós | 34 | **21** |
| 2 mapas, 15 nós | 58 | **30** |
| 3 mapas, 5 nós | 2 | 5 |
| 3 mapas, 10 nós | 7 | 10 |
| 3 mapas, 15 nós | 15 | 14 |

| Mortes no jogo base (% das mortes) | Simples | Elite | Ordem | Raid/Titã | Boss |
|---|---|---|---|---|---|
| Hoje | 15 | 4 | 26 | 15 | 39 |
| C ajustada | **1** | 2 | 2 | 18 | **78** |

Na C ajustada, o boss vira o muro (78% das mortes). Em troca, simples, elite e ordem dos mapas 1–2 quase não derrubam ninguém.

### Luta a luta, jogo base com 3 mapas: % de lutas perdidas (% com algum round perdido)

| Mapa | Tipo | Hoje | C ajustada |
|---|---|---|---|
| 1 | simples | 0,0% (7%) | 0,0% (7%) |
| 1 | elite | 2,3% (14%) | 0,0% (4%) |
| 1 | ordem | 4,2% (22%) | 0,0% (9%) |
| 1 | boss | 13,9% (63%) | **31,5%** (79%) |
| 2 | simples | 3,2% (18%) | 0,1% (5%) |
| 2 | elite | 3,1% (21%) | 1,7% (14%) |
| 2 | ordem | 13,7% (35%) | 0,8% (11%) |
| 2 | boss | 31,3% (69%) | **65,3%** (87%) |
| 3 | simples | 2,5% (13%) | 0,3% (4%) |
| 3 | elite | 3,7% (22%) | 12,6% (28%) |
| 3 | ordem | 26,7% (52%) | 9,1% (32%) |
| 3 | boss | 65,0% (94%) | 48,1% (87%) |

## 4. Carreira: 1ª vitória e diamantes (48 carreiras de até 40 runs)

| | Hoje | C ajustada |
|---|---|---|
| Carreiras que venceram | 48/48 | 48/48 |
| Run da 1ª vitória (mediana; metade entre) | 16 (11–19) | **12** (7–18) |
| Nós de árvore na 1ª vitória (mediana) | 21 | 20 |
| Tempo humano até a 1ª vitória (mediana) | ≈ 6 h | **≈ 5 h** |
| Diamantes acumulados até a 1ª vitória | 416 | 396 |

O tempo humano soma, run a run, a mediana real dos seus saves: 13 min por morte no mapa 1, 23 no mapa 2, 48 no mapa 3 e 36 por vitória.

| Runs | Hoje: nós no início | Hoje: vence | C ajustada: nós no início | C ajustada: vence | 💎 por run (hoje / C) |
|---|---|---|---|---|---|
| 1–5 | 1,4 | 1% | 4,2 | 6% | 17 / 29 |
| 6–10 | 7,8 | 5% | 14,9 | 10% | 28 / 36 |
| 11–15 | 16,8 | 20% | 22,4 | 18% | 39 / 40 |
| 16–20 | 24,9 | 45% | 28,2 | 39% | 51 / 46 |
| 21–25 | 34,2 | 68% | 35,5 | 54% | 58 / 52 |
| 26–30 | 43,0 | 82% | 42,3 | 62% | 60 / 54 |
| 31–35 | 50,6 | 93% | 48,9 | 73% | 63 / 57 |
| 36–40 | 55,5 | 94% | 53,6 | 75% | 67 / 61 |

Comparando com os seus alvos do jogo base:

| Alvo | Hoje | C ajustada |
|---|---|---|
| Árvore vazia: 5–10% | 1% ✘ | 6% ✔ |
| 20–30 nós: 40–50% | 45% ✔ | 39% ~ |
| 30 nós: 50–60% | 68% (34 nós) ✘ | 54% (35 nós) ✔ |

A C ajustada fica mais perto dos alvos da carreira. Ela é mais fácil no começo (o jogador avança mais nas primeiras runs, ganha mais XP e a árvore cresce mais rápido) e mais dura no meio. Hoje fica fácil demais no fim.

## 5. Endgame com os 24 decks prontos (% de vitória por nível, 360 runs por nível, ±5)

| Nível | Hoje* | Sem escala | Teto 3 | Teto 6 | Teto 9 | Escala cheia |
|---|---|---|---|---|---|---|
| 1–3 | 32 | 24 | 21 | 21 | 21 | 21 |
| 4–6 | 31 | 17 | 11 | 9 | 9 | 9 |
| 7–9 | 23 | 5 | 3 | 1 | 2 | 2 |
| 10–12 | 26 | 2 | 1 | 0 | 0 | 0 |
| 13–15 | 45 | 2 | 1 | 0 | 0 | 0 |
| 16–18 | 37 | 2 | 1 | 1 | 0 | 0 |
| **Média** | 32 | 9 | 6 | 5 | 5 | 5 |

\* Hoje: medição antiga com 10 decks. A medição com 24 decks e custom está rodando e entra na versão final.

| Onde morrem (prontos) | Simples | Elite | Ordem | Boss | Mapa 1 | Mapa 2 | Mapa 3 (% das runs) |
|---|---|---|---|---|---|---|---|
| Hoje* | 22 | 34 | 24 | 19 | 15 | 26 | 27 |
| C, sem escala | 9 | 30 | 14 | 47 | 58 | 24 | 8 |
| C, teto 6 | 14 | 34 | 17 | 34 | 71 | 17 | 6 |
| C, escala cheia | 23 | 33 | 17 | 26 | **75** | 14 | 5 |

Com deck pronto, a C ajustada barra o endgame já no mapa 1. O boss do mapa 1 perde 46% das lutas no endgame, contra 31% no jogo base. Os desafios do endgame (reforços, elites a mais, fadiga, comandantes) se somam ao boss, e o b1 = 0,9 não basta. O melhor deck pronto (fireline) vence 15% com escala cheia; 18 dos 24 ficam em 6% ou menos.

## 6. Decks custom

Montados pela busca automática com as regras de deck: 20 cartas, até 4 cópias, relíquia inicial escolhida entre as 43. Todos ficaram em 5 personagens × 4 cópias, o "deck meta" que você descreveu.

| Deck | Tema | Cartas | Relíquia | Custo |
|---|---|---|---|---|
| custom1 | Heróis | feline_swordsman, hero_darkelf, hero_fairy, hero_ib_shogun, hero_meowri (×4) | banner | 440 💎 |
| custom2 | Impulsive | archer, cannoneer, elf_halberdier, hero_ib_shogun, mountain_troll (×4) | chain | 400 💎 |
| custom3 | Verdant Covenant | bear_druid, dark_elf_archer, eagle_druid, gladiator, ranger (×4) | laststand | 340 💎 |
| custom4 | Devastator | elf_halberdier, feline_swordsman, orc_berserker, orc_fighter, viking (×4) | laststand | 260 💎 |
| custom5 | Sentinel | dark_elf_warrior, gladiator, pirate_admiral, shaman, shaolin (×4) | quickstart | 340 💎 |
| custom6 | Orc | bear_druid, orc_berserker, orc_fighter, warrior, woodland_scout (×4) | hourglass | 300 💎 |
| custom3_h1 | custom3 − 1 gladiator + Hart Lord ×1 | regra nova: 1 herói, 1 cópia | laststand | – |
| custom4_h1 | custom4 − 1 elf_halberdier + Troll King ×1 | regra nova | laststand | – |

### Vitória média nos 18 níveis (270 runs por deck)

| Deck | Sem escala | Teto 3 | Teto 6 | Teto 9 | Escala cheia |
|---|---|---|---|---|---|
| 24 prontos (média) | 9 | 6 | 5 | 5 | 5 |
| custom1 (16 heróis) | 73 | 68 | 64 | 57 | 50 |
| custom2 (4 heróis) | 70 | 61 | 57 | 53 | 50 |
| custom3 | 66 | 57 | 50 | 46 | 45 |
| custom4 | 52 | 50 | 44 | 37 | 34 |
| custom5 | 53 | 45 | 42 | 37 | 34 |
| custom6 | 50 | 46 | 38 | 36 | 33 |
| custom3_h1 (1 herói) | 69 | 61 | 53 | 47 | 42 |
| custom4_h1 (1 herói) | 58 | 47 | 49 | 44 | 39 |

**Heróis × sem heróis:**

| Comparação | Resultado |
|---|---|
| Com herói (custom1–2) × sem herói (custom3–6) | Os dois com herói são os mais fortes: +16 pontos sem escala e +14 com escala cheia, na média |
| Regra nova, 1 cópia (custom3/4 × _h1) | Muda +3 a +6 pontos sem escala e −3 a +5 com escala cheia, dentro da margem (±6). Com 1 cópia, o herói deixa de decidir |

Os heróis são fortes, mas não quebram o jogo: o deck com 16 heróis fica 5 a 7 pontos acima do melhor sem herói. A regra de 1 cópia praticamente zera essa vantagem. Isso abre espaço para a passiva de 6 personagens.

## 7. Escala por desafio: qual teto e quando

% de vitória, média dos 6 decks custom (90 runs por nível, ±10):

| Nível | Sem escala | Teto 3 | **Teto 6** | Teto 9 | Escala cheia |
|---|---|---|---|---|---|
| 1 | 90 | 86 | 86 | 86 | 86 |
| 3 | 83 | 77 | 77 | 77 | 77 |
| 6 | 78 | 66 | 61 | 61 | 61 |
| 9 | 54 | 48 | 43 | 34 | 34 |
| 12 | 37 | 31 | 30 | 22 | 23 |
| 13 | 44 | 37 | **24** | 17 | 13 |
| 15 | 49 | 47 | 37 | 21 | 13 |
| 18 | 39 | 32 | **24** | 18 | **4** |
| Menor nível | 37 | 31 | **24** | 17 | 4 |

**Recomendação: teto 6.** A escala soma 1% de força por desafio, até 6 desafios (+6%), e congela a partir do nível 6.

| Critério | Teto 6 |
|---|---|
| "Manter o desafio no começo do endgame" | A escala não decide o começo: nos níveis 1–3 ela só vale 1–3%, e todas as variantes dão o mesmo resultado. O começo é decidido pela C ajustada e pelos desafios |
| "Não pode ser impossível" | Nenhum nível abaixo de 24% (média custom). Com escala cheia, os níveis 13–18 caem para 4–19%, e os custom sem herói chegam a 0% no nível 18 |
| Curva | 86% no nível 1 → 61% no 6 → 43% no 9 → 24–37% de 12 a 18. Cai como uma rampa, sem desabar |
| Teto 9 | Fica entre teto 6 e cheia; o menor nível é 17%. Serve se você quiser o fim mais duro |

Com decks prontos, nenhum teto salva o endgame: tudo fica ≤ 2% a partir do nível 7.

## 8. Diamantes

| Endgame (prontos) | 💎 por run (média) | Vitória | Derrota | Runs para um custom de 300–440 💎 |
|---|---|---|---|---|
| Sem escala | 31 | 73 | 27 | 10–14 |
| Teto 6 | 24 | 72 | 21 | 12–18 |
| Escala cheia | 21 | 72 | 18 | 14–21 |

O jogador chega à 1ª vitória com cerca de 400 💎 acumulados: dá para comprar 1 deck custom inteiro na hora em que o endgame abre. Como o custo supõe comprar as 20 cartas na loja pelo preço da raridade, boosters e cartas que o jogador já tem baixam esse valor.

## 9. O que você precisa decidir

| # | Decisão | Opções |
|---|---|---|
| 1 | Endgame com deck pronto | **(a)** Aceitar: o endgame é feito para deck custom (prontos ≈ 0% a partir do nível 7). **(b)** Aliviar os desafios do endgame ou o boss do mapa 1 *só no endgame*, para os prontos chegarem a 15–25% |
| 2 | Teto da escala | **Teto 6** (recomendo) ou teto 9 (fim mais duro) |
| 3 | Jogo base da C ajustada | Começo mais fácil (1 mapa/0 nós: 31% contra 15%) e meio mais duro (2 mapas/15 nós: 30% contra 58%). Na carreira, bate os alvos melhor que hoje |
| 4 | Simples que derruba | Continua sem solução por força (1% das mortes). Segue a opção 3 da rodada 2: perigo por mecanismo |
| 5 | Heróis | A regra de 1 cópia neutraliza a vantagem. Isso abre espaço para a ideia da passiva de 6 personagens, que continua em espera |

**Minha recomendação:** C ajustada + teto 6, com a decisão 1(b) testada numa próxima rodada curta. A decisão 1(b) é aliviar só o boss do mapa 1 no endgame, com um b1 próprio do endgame entre 0,7 e 0,8. Pela grade da alavanca 7, isso tira a maioria das mortes do mapa 1 sem mexer no jogo base.

## Arquivos

- `rodada3.py`, `rodada3.out`: a rodada completa.
- `rodada3_tabelas.py`, `rodada3_tabelas.md`: todas as tabelas, incluindo luta a luta no endgame.
- `../custom/busca_decks.py`, `busca.out`, `busca_log.jsonl`, `decks_custom.json`: a busca dos decks custom.
- `../custom/heroi_regra.py`, `decks_heroi1.json`: os decks com a regra de 1 herói.
- `otim_b1.py`, `otim_b1_log.jsonl`: a grade da alavanca 7.
- `matriz_cadj.md`, `matriz_cadj.pdf`: a força de cada luta, hoje × C ajustada.
- Saídas brutas: `balance/out/r3/`, `custom_busca/`, `custom_heroi1/`, `otim_b1/`.
