# Etapa 7: otimizador e validação do modelo de poder (30/11/2026)

Nada foi alterado no jogo real. Tudo rodou na cópia de teste (`game_v65_teste`), com o modelo ligado só por variante.

## 1. Resumo em 5 linhas

1. O otimizador encontrou a melhor combinação dentro da faixa aprovada: **k 0,40 · g 1,075 · W 1,41 · α 0,35**.
2. Pela 1ª vez, o endgame entrou na faixa em boa parte dos níveis. A média foi de **32% hoje para 40%**, e os níveis dentro de 40–70% passaram de 4 para 10 de 18. O boss virou o muro: **86% das mortes**, contra 19% hoje.
3. O custo é grande. **Simples, elite e ordem ficaram triviais nos mapas 1 e 2** (cerca de 0% de derrota). Isso quebra duas decisões suas: "a batalha simples pode derrubar uma run mal montada" e "os mapas 1 e 2 continuam sendo um desafio".
4. O jogo base não ficou preservado por inteiro: a 1ª run (0 nós) foi de 15% para 28% de vitória.
5. **Não recomendo aplicar nenhum candidato.** O problema não é de número. O objetivo que dei ao otimizador não cobrava as regras por tipo de luta, e ele concentrou toda a dificuldade no boss. Na seção 6 está a correção de método, que precisa do seu OK.

## 2. O que foi feito esta noite

| Passo | O que | Amostra |
|---|---|---|
| Busca | 45 combinações: hipercubo latino (10) + busca por coordenadas (35) | Cada uma: 4 grupos do jogo base × 10 decks × 8 seeds + 6 níveis de endgame × 10 decks × 6 seeds |
| Validação | As 3 melhores, com a amostra grande das medições de hoje | Base: 8 grupos × 240 runs. Endgame: 18 níveis × 150 runs (±8 pontos de margem por célula) |
| Comparação | Mesmas seeds e decks do jogo de hoje (e9, e11, e13) | Mesmo tamanho de amostra |

O objetivo do otimizador pedia três coisas:

- jogo base igual a hoje (±6 pontos por grupo);
- endgame entre 40% e 70% em cada nível;
- boss com pelo menos 50% das mortes do endgame.

## 3. Os 3 candidatos

| | k (nível geral) | g (degrau) | W (muro do boss) | α (peso da árvore) |
|---|---|---|---|---|
| Hoje, escrito no modelo | 0,54 | 1,064 | 1,05 | – |
| **Cand 1** (melhor nota) | 0,40 | 1,075 | 1,41 | 0,35 |
| Cand 2 | 0,40 | 1,075 | 1,33 | 0,35 |
| Cand 3 | 0,40 | 1,075 | 1,41 | 0,45 |

Os três ficaram em k = 0,40, o limite inferior da faixa. O otimizador queria ir mais baixo, ou seja, deixar o inimigo comum ainda mais fraco.

## 4. Validação: jogo base (% de vitória, ±margem de 95%)

| Grupo | Hoje | Cand 1 | Cand 2 | Cand 3 |
|---|---|---|---|---|
| 1 mapa, 0 nós | 15 ±4 | **28** ±6 | 39 ±6 | 33 ±6 |
| 1 mapa, 5 nós | 54 ±6 | 53 ±6 | 68 ±6 | 60 ±6 |
| 2 mapas, 5 nós | 12 ±4 | 16 ±5 | 28 ±6 | 20 ±5 |
| 2 mapas, 10 nós | 33 ±6 | 35 ±6 | 48 ±6 | 38 ±6 |
| 2 mapas, 15 nós | 57 ±6 | **45** ±6 | 55 ±6 | 45 ±6 |
| 3 mapas, 5 nós | 2 ±2 | 6 ±3 | 12 ±4 | 8 ±3 |
| 3 mapas, 10 nós | 5 ±3 | **18** ±5 | 24 ±5 | 19 ±5 |
| 3 mapas, 15 nós | 18 ±5 | 24 ±5 | 31 ±6 | 24 ±5 |

O Cand 1 preserva 5 de 8 grupos. Três ficam fora: o começo com 0 nós fica mais fácil, os 15 nós em 2 mapas ficam mais difíceis, e os 10 nós em 3 mapas ficam mais fáceis. O Cand 2 deixa o jogo base fácil demais.

## 5. Validação: endgame (% de vitória por nível de desafio, 150 runs cada)

| Nível | Hoje | Cand 1 | Cand 2 | Cand 3 |
|---|---|---|---|---|
| 1 | 26 | 35 | 50 | 34 |
| 2 | 37 | 49 | 66 | 49 |
| 3 | 34 | 57 | 73 | 57 |
| 4 | 25 | 54 | 66 | 51 |
| 5 | 32 | 55 | 66 | 54 |
| 6 | 37 | 41 | 58 | 40 |
| 7 | 21 | 37 | 40 | 33 |
| 8 | 27 | 42 | 51 | 33 |
| 9 | 21 | 26 | 35 | 22 |
| 10 | 18 | 29 | 35 | 22 |
| 11 | 25 | 25 | 36 | 21 |
| 12 | 36 | 33 | 47 | 29 |
| 13 | 45 | 43 | 55 | 36 |
| 14 | 48 | 46 | 53 | 39 |
| 15 | 41 | 42 | 52 | 34 |
| 16 | 44 | 40 | 49 | 30 |
| 17 | 34 | 32 | 40 | 26 |
| 18 | 32 | 29 | 37 | 25 |
| **Média** | **32** | **40** | **51** | **35** |
| Níveis entre 40% e 70% | 4 de 18 | 10 de 18 | 13 de 18 | 5 de 18 |
| Mortes no boss | 19% | **86%** | 78% | 87% |
| Mortes em elite e ordem | 59% | 13% | 21% | 13% |
| Mortes em batalha simples | 22% | 1% | 1% | 0% |

## 6. Por que não recomendo: o que acontece luta a luta (Cand 1, endgame)

| Mapa | Tipo | Lutas com algum round perdido (hoje → Cand 1) | Lutas perdidas (hoje → Cand 1) |
|---|---|---|---|
| 1 | simples | 1% → 0% | 0,1% → 0,0% |
| 1 | elite | 11% → 1% | 3,1% → 0,1% |
| 1 | ordem | 16% → 2% | 4,0% → 0,1% |
| 1 | boss | 21% → 60% | 3,2% → **27,4%** |
| 2 | simples | 7% → 0% | 1,5% → 0,0% |
| 2 | elite | 16% → 4% | 5,1% → 0,7% |
| 2 | ordem | 27% → 5% | 9,2% → 0,7% |
| 2 | boss | 25% → 59% | 7,0% → **30,5%** |
| 3 | simples | 11% → 1% | 3,1% → 0,1% |
| 3 | elite | 17% → 9% | 6,1% → 2,3% |
| 3 | ordem | 37% → 21% | 17,6% → 8,1% |
| 3 | boss | 75% → 74% | 16,4% → 15,0% |

(Tabelas completas, incluindo raids e o jogo base: `lutas_cand1.md` e `lutas_cand2.md`.)

O Cand 1 respeita no papel a escada simples < elite < ordem < boss e a diagonal, porque o modelo é construído assim. Na prática, ele quebra quatro decisões suas:

| Decisão (ETAPA1) | Cand 1 |
|---|---|
| Boss = muro | ✔ 86% das mortes |
| A batalha simples pode derrubar uma run mal montada | ✘ 0% de derrota |
| Mapas 1 e 2 continuam um desafio, sem ficar chato | ✘ fora o boss, quase todas as lutas acabam 3×0 |
| A mesma luta é mais difícil no mapa 3 do que no 1 | ✘ o boss do mapa 1 derruba 27% e o do mapa 3, 15% (mortes por mapa: 25% / 22% / 13%) |

A causa está no método, não nos números:

1. **O objetivo do otimizador só olhava resultados de run** (vitória por grupo e % de mortes no boss). Nenhum termo cobrava as regras por tipo de luta. O caminho mais barato para "endgame 40–70% e boss = muro" foi enfraquecer todo o resto (k no mínimo) e pôr toda a dificuldade num único ponto (W alto). Isso é otimização literal de um alvo incompleto. A falha foi minha ao montar o alvo.
2. **Com um só k para todos os tipos, o modelo não consegue ter batalhas comuns ameaçadoras e endgame vencível ao mesmo tempo.** Hoje, simples, elite e ordem matam 81% das runs do endgame. Para o endgame chegar a 40–70%, elas precisam ficar mais fracas, e o degrau g é o mesmo em todo o mapa.
3. **O boss do mapa 1 ficou mais letal que o do mapa 3.** O F50 foi medido com o jogador de 20 nós. Com α = 0,35, o boss do mapa 1 no endgame continua forte demais para quem já passou por ele muitas vezes.

## 7. O que dá para aproveitar

- **A ferramenta funciona.** O modelo ligado na cópia de teste, o otimizador e a validação com amostra grande agora rodam sozinhos, de ponta a ponta, em cerca de 4 horas.
- **Aprendizado medido:** o endgame consegue entrar em 40–70% (o Cand 2 acerta 13 de 18 níveis) quando a dificuldade sai das lutas comuns. O que falta é um alvo que diga quanto as lutas comuns devem pesar.
- **Hoje, escrito no modelo** (para referência): k 0,54, g 1,064, W 1,05. Ou seja, degraus pequenos e um boss que não é muro. Isso confirma, em número, o que você sentia.

## 8. Próximo passo proposto (método, precisa do seu OK)

Transformar as decisões que já existem em alvos medidos pelo otimizador, sem tabela nova inventada:

| Decisão existente | Como vira alvo medido |
|---|---|
| Boss = muro | Boss com a maior fatia das mortes (como hoje: ≥ 50%) |
| A batalha simples pode derrubar uma run mal montada (rara) | Batalhas simples com uma fatia pequena, mas não zero, das mortes (ex.: ≥ 3%) |
| Mapas 1 e 2 continuam um desafio | Elite e ordem dos mapas 1–2 com uma fatia das mortes ≥ a das simples, e lutas com round perdido acima de zero |
| Mapa 1 < mapa 2 < mapa 3 | % de derrota por luta crescente entre mapas, para o mesmo tipo |
| Jogo base preservado | Como agora (±6 pontos) |
| Endgame 40–70% | Como agora |

Para o modelo ter liberdade de cumprir isso, eu daria ao otimizador **um k por tipo de luta** (simples, elite, ordem e boss, com a ordem entre eles travada), no lugar de um k único e W. São 5 a 6 parâmetros, o que pede de 60 a 80 avaliações (uma noite). As faixas de α e o jogo base continuam como você aprovou.

Os números das porcentagens acima ("≥ 3%", "≥ 50%") são pontos de partida para você corrigir. Não rodo nada sem o seu OK.

## Arquivos

- `otim_log.jsonl` / `otim.out`: as 45 avaliações.
- `valid.out`, `valid_resumo.json`, `analisar_valid.py`: validação dos 3 candidatos.
- `lutas_valid.py`, `lutas_cand1.md`, `lutas_cand2.md`: derrota por mapa e tipo de luta.
- `matriz_modelo.py`, `matriz_modelo_cand1.md`: fator total por luta, hoje vs modelo (0/20/45 nós).
- Saídas brutas: `balance/out/otim/`, `balance/out/valid/`.
