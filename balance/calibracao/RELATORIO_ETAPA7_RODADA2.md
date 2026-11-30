# Etapa 7, 2ª rodada: um nível por tipo de luta + alvos por tipo (30/11/2026)

Nada foi alterado no jogo real. Tudo rodou na cópia de teste (`game_v65_teste`).

## 1. Resumo

1. **Nenhuma combinação cumpre os 6 alvos ao mesmo tempo.** O conflito é sempre o mesmo: "a batalha simples pode derrubar uma run" × "jogo base igual a hoje e endgame entre 40% e 70%".
2. Mesmo com um nível separado para cada tipo de luta, a busca (75 combinações) voltou praticamente ao candidato da noite. O boss vira o muro, o endgame entra na faixa e as simples quase nunca matam.
3. O único ponto em que as simples matam (4% das mortes) deixa o jogo inteiro duro demais: endgame com 11% de vitória e 62–65% das runs morrendo no boss do mapa 1.
4. **É uma decisão sua, não de número:** qual regra cede. As opções estão na seção 5.

## 2. O que foi feito

| Passo | Detalhe |
|---|---|
| Modelo | Um nível por tipo de luta (simples ≤ elite ≤ ordem ≤ boss, ordem travada); degrau entre mapas; peso da árvore (α 0,3–0,7) |
| Alvos | Boss ≥ 50% das mortes · simples entre 3% e 10% · elite + ordem ≥ simples · mapa 1 < 2 < 3 e diagonal (por % de derrota em cada luta) · jogo base ±6 · endgame 40–70% |
| Busca | 75 combinações (16 iniciais + busca por coordenadas). O peso do alvo das simples foi aumentado no meio, e as notas já calculadas foram refeitas |
| Validação | 4 candidatos, com a mesma amostra grande de hoje: 240 runs por grupo do jogo base e 150 por nível de endgame |

## 3. Candidatos validados

| | Simples | Elite | Ordem | Boss | Degrau entre mapas | α |
|---|---|---|---|---|---|---|
| Hoje, no modelo | 0,54 | 0,58 | 0,61 | 0,68 | 1,064 | – |
| **A** (melhor nota) | 0,40 | 0,43 | 0,46 | 0,70 | 1,075 | 0,35 |
| **B** (ordem quase igual à elite) | 0,40 | 0,43 | 0,44 | 0,66 | 1,075 | 0,35 |
| **C** (o ponto em que as simples matam) | 0,56 | 0,59 | 0,59 | 0,84 | 1,021 | 0,49 |

O nível é a fração da força que deixaria o jogador de 20 nós em 50% contra aquela luta. A é idêntico ao candidato 1 da noite e reproduziu exatamente os mesmos números, o que confirma que o simulador é estável. Houve uma combinação com nota um pouco melhor depois da correção de peso (α 0,40); ela ficou a menos de 0,05 de A em tudo e não foi validada à parte. Um 4º candidato (elite quase igual à simples) teve números praticamente iguais a B e ficou fora das tabelas.

## 4. Validação

### Os 6 alvos

| Alvo | Hoje | A | B | C |
|---|---|---|---|---|
| Boss ≥ 50% das mortes | 27% ✘ | 81% ✔ | 75% ✔ | 64% ✔ |
| Simples entre 3% e 10% das mortes | 19% ✘ | 0% ✘ | 0% ✘ | 4% ✔ |
| Elite + ordem ≥ simples | 46% ✔ | 7% ✔ | 10% ✔ | 26% ✔ |
| Endgame entre 40% e 70% (níveis na faixa) | 4 de 18 ✘ | 10 de 18 ~ | 13 de 18 ~ | 0 de 18 ✘ |
| Endgame, média | 32% | 40% | 52% | **11%** |
| Jogo base igual a hoje (grupos dentro de ±6) | 8 de 8 | 5 de 8 ~ | 1 de 8 ✘ | 4 de 8, mas os outros 4 muito mais duros ✘ |
| Mapa 1 < 2 < 3 (boss) | ✔ | ✘ boss M1 > M3 | ✘ | ✘ |

(Mortes somando jogo base e endgame. As 3 colunas de "mortes" de hoje somam 27 + 19 + 46 = 92%; o resto, 8%, é raid/Titã.)

### Jogo base (% de vitória)

| Grupo | Hoje | A | B | C |
|---|---|---|---|---|
| 1 mapa, 0 nós | 15 | 27 | 39 | 11 |
| 1 mapa, 5 nós | 54 | 53 | 68 | 29 |
| 2 mapas, 5 nós | 12 | 16 | 28 | 6 |
| 2 mapas, 10 nós | 33 | 35 | 48 | 10 |
| 2 mapas, 15 nós | 57 | 45 | 54 | 20 |
| 3 mapas, 5 nós | 2 | 6 | 12 | 3 |
| 3 mapas, 10 nós | 5 | 18 | 25 | 5 |
| 3 mapas, 15 nós | 18 | 24 | 30 | 11 |

### Endgame (% de vitória, níveis 1 → 18)

| | 1–3 | 4–6 | 7–9 | 10–12 | 13–15 | 16–18 | Média |
|---|---|---|---|---|---|---|---|
| Hoje | 26 · 37 · 34 | 25 · 32 · 37 | 21 · 27 · 21 | 18 · 25 · 36 | 45 · 48 · 41 | 44 · 34 · 32 | 32 |
| A | 35 · 49 · 57 | 54 · 55 · 41 | 37 · 42 · 26 | 29 · 25 · 33 | 43 · 46 · 42 | 40 · 32 · 29 | 40 |
| B | 49 · 66 · 73 | 66 · 68 · 61 | 41 · 51 · 37 | 35 · 37 · 49 | 56 · 57 · 54 | 50 · 42 · 37 | 52 |
| C | 19 · 22 · 32 | 18 · 23 · 15 | 10 · 8 · 6 | 1 · 4 · 5 | 8 · 6 · 5 | 5 · 5 · 4 | 11 |

### Onde as runs morrem (endgame, % das runs)

| | Mapa 1 | Mapa 2 | Mapa 3 |
|---|---|---|---|
| Hoje | 15 | 26 | 27 |
| A | 25 | 22 | 13 |
| B | 16 | 20 | 12 |
| C | **65** | 16 | 8 |

(Tabelas por luta: `lutas2_cand1.md` (A), `lutas2_cand3.md` (B), `lutas2_cand4.md` (C).)

## 5. Por que não fecha, e o que você precisa decidir

**A batalha simples funciona como um degrau, não como uma rampa.** Com a mesma força em todas as simples, ou o jogador quase sempre vence, ou começa a perder. Como há cerca de 18 simples por run, para elas responderem por 3–10% das mortes cada uma precisa derrubar uma vez a cada 200–500 lutas. Quando o nível sobe o suficiente para isso (C), elite, ordem e principalmente o boss do mapa 1 sobem junto, e o jogo desaba. Mexer na força não chega nesse ponto de forma estável.

O mesmo vale, em menor grau, para "mapas 1 e 2 continuam um desafio": em A e B, fora o boss, quase toda luta dos mapas 1–2 acaba 3×0.

E em todas as combinações o boss do mapa 3 derruba menos que o do mapa 1 no endgame. Quem chega ao mapa 3 já é o jogador que passou pelos outros dois.

| Opção | O que significa | Custo |
|---|---|---|
| **1. Ficar com A** | Boss = muro, endgame perto da faixa (média 40%), jogo base quase igual | Simples e elite dos mapas 1–2 deixam de ameaçar. "Simples pode derrubar" e "mapas 1–2 continuam desafio" ficam sem cumprir |
| **2. Ficar com B** | Endgame mais dentro da faixa (13 de 18 níveis) | O jogo base fica bem mais fácil que hoje (1ª run 15% → 39%) |
| **3. Simples perigosa por mecanismo, não por força** | Manter A e criar uma forma de a batalha simples às vezes ser perigosa (ex.: uma simples rara com um inimigo mais forte, ou um "modificador" visível na luta). Isso tira o degrau: o perigo vira raro por desenho | Exige uma regra nova de jogo; tem que ser desenhada, implementada no teste e medida |
| **4. Manter hoje** | Nada muda | O boss continua não sendo muro e o endgame fica em 32% |

**Minha recomendação: opção 3, partindo de A.** A resolve o boss e o endgame, e o único problema que sobra (lutas comuns sem perigo) não tem solução com número; a força só tem um botão por tipo, e esse botão é um degrau. Se você quiser algo aplicável já, a opção 1 é a mais próxima de todos os alvos.

## Arquivos

- `otimizar2.py`, `otim2.out`, `otim2_log.jsonl`: a busca (75 combinações, com notas por alvo).
- `validar2.py`, `valid2.out`, `valid2b.out`, `analisar_valid2.py`, `valid2_resumo.json`: a validação.
- `lutas2_cand1.md` (A), `lutas2_cand3.md` (B), `lutas2_cand4.md` (C): derrota por mapa e tipo de luta.
- `game_v65_teste/dist/power-model.js`: o modelo, agora com um nível por tipo (desligado por padrão).
- Saídas brutas: `balance/out/otim2/`, `balance/out/valid2/`.
