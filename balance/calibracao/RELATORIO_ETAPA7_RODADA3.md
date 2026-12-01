# Etapa 7, 3ª rodada: C ajustada, escala por desafio com teto, decks custom e carreira (01/12/2026)

Nada foi alterado no jogo real. Tudo rodou na cópia de teste (`game_v65_teste`). Nada foi enviado ao ChatGPT.

## 1. Resumo

> **Correção (09:45 UTC):** a 1ª versão deste relatório tinha um erro meu. No endgame, usei a árvore travada em cap300 em todos os níveis. O método validado (e9) aumenta o teto com o nível: cap300 no nível 1, árvore cheia a partir do 14. O endgame foi refeito com o teto certo (`rodada3b.py`), e o "hoje" refeito bate exatamente com a medição antiga nos 10 decks em comum. **Jogo base, carreira, diamantes da carreira e decks custom não mudam.** Do endgame corrigido já saíram "hoje" e a C ajustada com teto 6, completos (10:00 UTC). As outras variantes de escala seguem rodando, e a recomendação de teto fica para quando terminarem.

1. **A 1ª vitória chega antes na C ajustada:** run 12 (≈ 5 h de jogo, 20 nós), contra a run 16 (≈ 6 h, 21 nós) de hoje. Nesse momento o jogador acumulou cerca de 400 💎, o preço de um deck custom forte (260–440).
2. **Jogo base:** a C ajustada bate melhor os seus alvos de carreira (árvore vazia 6%, 35 nós 54%). Em troca, o boss vira 78% das mortes e as batalhas simples quase nunca matam (1%).
3. **Endgame com os 24 decks prontos, C ajustada com teto 6:** 24–34% nos níveis 1–5, 6–17% nos níveis 6–12 e 19–24% nos níveis 13–18 (média de 20%). Hoje fica entre 18% e 47% (média de 31%). Fica mais difícil, mas não impossível. Na C ajustada, 41% das runs morrem no mapa 1, contra 15% hoje.
4. **Os decks custom são muito mais fortes que os prontos:** 66% a 89% na C ajustada com teto 6 (níveis 1–12) e 79% a 93% hoje. Se o endgame é feito para deck custom, ele está fácil, tanto hoje quanto na C ajustada. É o caso que você previu: "podemos ver que devemos deixar até o jogo mais difícil".
5. **Heróis:** o deck com 16 heróis e o com 4 Shoguns são os 2 mais fortes. Os números de heróis × sem heróis e da regra de 1 cópia (seção 6) vêm da medição com cap300 e precisam ser confirmados no endgame corrigido. A comparação entre os decks deve se manter.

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

## 5. Endgame corrigido (teto de árvore por nível), % de vitória

24 decks prontos: 360 runs por nível (±5). 6 custom: 90 runs por nível (±10).

| Nível | Hoje, prontos | C teto 6, prontos | Hoje, custom | C teto 6, custom |
|---|---|---|---|---|
| 1 | 26 | 24 | 87 | 86 |
| 2 | 32 | 30 | 90 | 94 |
| 3 | 32 | 34 | 88 | 92 |
| 4 | 22 | 25 | 86 | 84 |
| 5 | 33 | 26 | 87 | 81 |
| 6 | 32 | 17 | 90 | 73 |
| 7 | 22 | 12 | 87 | 76 |
| 8 | 25 | 15 | 81 | 76 |
| 9 | 23 | 12 | 80 | 74 |
| 10 | 18 | **6** | 76 | 61 |
| 11 | 23 | 9 | 87 | 71 |
| 12 | 35 | 16 | 91 | 78 |
| 13 | 43 | 24 | 92 | 83 |
| 14 | 47 | 22 | 88 | 87 |
| 15 | 39 | 24 | 87 | 84 |
| 16 | 42 | 21 | 92 | 89 |
| 17 | 36 | 19 | 84 | 84 |
| 18 | 31 | 20 | 86 | 78 |
| **Média 1–18** | **31** | **20** | **87** | **81** |

| Onde morrem (prontos) | Simples | Elite | Ordem | Boss | Mapa 1 | Mapa 2 | Mapa 3 (% das runs) |
|---|---|---|---|---|---|---|---|
| Hoje | 21 | 33 | 26 | 19 | 15 | 28 | 26 |
| C ajustada, teto 6 (níveis 1–13, parcial) | 4 | 33 | 12 | **51** | **41** | 27 | 13 |

Na C ajustada, o boss vira o muro também no endgame. Ainda assim, o mapa 1 concentra as mortes, e o boss do mapa 1 continua sendo o ponto mais duro.

| Diamantes no endgame (prontos) | 💎 por run |
|---|---|
| Hoje | 53 |
| C ajustada, teto 6 | 40 |

## 6. Decks custom

Montados pela busca automática com as regras de deck: 20 cartas, até 4 cópias, relíquia inicial entre as 43. Todos ficaram em 5 personagens × 4 cópias, o "deck meta" que você descreveu. A nota da busca foi medida no nível 6 com cap300. Isso não muda os decks, só o número que serviu para escolhê-los.

| Deck | Tema | Cartas (×4) | Relíquia | Custo | Hoje (níveis 1–18) | C teto 6 (níveis 1–12) |
|---|---|---|---|---|---|---|
| custom1 | Heróis | feline_swordsman, hero_darkelf, hero_fairy, hero_ib_shogun, hero_meowri | banner | 440 💎 | 93 | 87 |
| custom2 | Impulsive | archer, cannoneer, elf_halberdier, hero_ib_shogun, mountain_troll | chain | 400 💎 | 93 | 89 |
| custom3 | Verdant Covenant | bear_druid, dark_elf_archer, eagle_druid, gladiator, ranger | laststand | 340 💎 | 90 | 82 |
| custom4 | Devastator | elf_halberdier, feline_swordsman, orc_berserker, orc_fighter, viking | laststand | 260 💎 | 84 | 76 |
| custom5 | Sentinel | dark_elf_warrior, gladiator, pirate_admiral, shaman, shaolin | quickstart | 340 💎 | 79 | 73 |
| custom6 | Orc | bear_druid, orc_berserker, orc_fighter, warrior, woodland_scout | hourglass | 300 💎 | 82 | 66 |
| 24 prontos (média) | – | – | – | – | 31 | 19 |

**Heróis × sem heróis:**

| Comparação | Resultado |
|---|---|
| Com herói (custom1–2) × sem herói (custom3–6), C teto 6 | 88% × 74% (+14 pontos) |
| Com herói × sem herói, hoje | 93% × 84% (+9 pontos) |
| Regra nova de 1 cópia (custom3/4 + 1 herói), medição com cap300 | +3 a +6 pontos, dentro da margem. Será refeita no endgame corrigido (está na fila) |

## 7. Escala por desafio: teto

**A recomendação fica para quando as variantes corrigidas terminarem.** Já rodou o teto 6 até o nível 13; faltam a escala cheia, sem escala, teto 9 e teto 3, nessa ordem, cerca de 1 h cada.

O que já dá para dizer:

| Ponto | Situação |
|---|---|
| Começo do endgame | A escala não decide o começo: nos níveis 1–3 ela vale só 1–3%, e todas as variantes dão o mesmo resultado. O desafio do começo vem do nível de força e dos desafios |
| C teto 6 | Nenhum nível abaixo de 6% com deck pronto (o mínimo é o nível 10) e nenhum abaixo de 61% com custom. Não fica impossível |
| Peso da escala | Na medição com cap300, sem escala e escala cheia diferiam cerca de 4 pontos com deck pronto e até 23 com custom. Esse sentido deve se manter, mas o tamanho será medido de novo |

## 8. O que você precisa decidir

| # | Decisão | Situação |
|---|---|---|
| 1 | Adotar a C ajustada (b1 0,9) | A carreira melhora (1ª vitória na run 12, ≈ 5 h). O endgame com deck pronto cai de 31% para 20% (média dos 18 níveis), sem ficar impossível. Bom candidato |
| 2 | Endgame com deck custom | Fácil hoje (87%) e na C ajustada (81%). Se o endgame é para deck custom, ele precisa endurecer, mas de um jeito que não esmague os prontos (20%). Exemplo: desafios que pesam mais em níveis altos. Isso fica para depois das variantes de escala |
| 3 | Teto da escala | Aguardando as variantes corrigidas |
| 4 | Simples que derruba | Continua sem solução por força (1% das mortes no jogo base). Segue a opção 3 da rodada 2: perigo por mecanismo |
| 5 | Heróis | Os decks com herói são os mais fortes (+9 a +14). Isso é coerente com a ideia de raridade Lendária e 1 cópia, que segue em espera |

## Arquivos

- `rodada3.py`, `rodada3.out`: a rodada (jogo base, carreira; o endgame dela usou cap300 por erro).
- `rodada3b.py`, `rodada3b.out`: o endgame refeito com o teto de árvore por nível.
- `rodada3_tabelas.py`: gera as tabelas. `rodada3_tabelas.md`: tabelas da rodada 3 (endgame com cap300). `rodada3b_tabelas.md`: tabelas com o endgame corrigido (parcial).
- `../custom/busca_decks.py`, `busca.out`, `busca_log.jsonl`, `decks_custom.json`: a busca dos decks custom.
- `../custom/heroi_regra.py`, `decks_heroi1.json`: os decks com a regra de 1 herói.
- `otim_b1.py`, `otim_b1_log.jsonl`: a grade da alavanca 7.
- `matriz_cadj.md`, `matriz_cadj.pdf`: a força de cada luta, hoje × C ajustada.
- Saídas brutas: `balance/out/r3/`, `balance/out/r3b/` (endgame corrigido), `custom_busca/`, `custom_heroi1/`, `otim_b1/`.
