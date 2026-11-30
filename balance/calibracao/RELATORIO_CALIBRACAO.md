# Calibração: simulador × Carlos (30/11/2026)

**Fonte humana:** 308 lutas das carreiras C3 (v57-R3) e C4 (v58/v64, mais os 3 playtests do endgame de 23/11). Runs únicas por id.
- A C1 ficou de fora: versão antiga (v56), sem trava de mapas e sem registro da árvore por run.

**Fonte do simulador:** só simulações que já existiam, sem rodar nada novo.
- Fase A: `e13` (1 mapa, 0 e 5 nós).
- Fases B e C: `e11` "hoje" (2 e 3 mapas, 5, 10 e 15 nós).
- Fase D: `e9`, nível 1 do endgame (1 desafio do bloco 1, cerca de 21 nós). É o mesmo cenário dos playtests de 23/11.

**Método (observado ÷ esperado):** para cada luta do Carlos, pega-se a taxa do simulador na mesma célula: fase da carreira, árvore mais próxima, mapa e tipo de luta. A soma dessas taxas dá o número de derrotas que o simulador teria nas mesmas lutas.

Fases: A = só o mapa 1; B = mapa 2 liberado; C = mapa 3 liberado, antes da vitória; D = endgame.
Raid e Titã: derrota = 0×5.

| Célula | Lutas do Carlos | Derrotas: Carlos / simulador esperado | Rodadas perdidas: Carlos / simulador | 3×0 (ou sem perder rodada): Carlos / simulador |
|---|---|---|---|---|
| simples 1 | 82 | 0 / 0.1 | 4% / 2% | 90% / 95% |
| simples 2 | 53 | 0 / 1.8 | 8% / 8% | 77% / 85% |
| simples 3 | 26 | 2 / 0.6 | 10% / 5% | 85% / 89% |
| elite 1 | 28 | 1 / 1.4 | 9% / 9% | 79% / 84% |
| elite 2 | 15 | 0 / 0.5 | 13% / 7% | 60% / 84% |
| elite 3 | 8 | 0 / 0.2 | 4% / 8% | 88% / 84% |
| ordem 1 | 32 | 1 / 2.6 | 13% / 13% | 72% / 78% |
| ordem 2 | 17 | 1 / 2.2 | 19% / 18% | 59% / 71% |
| ordem 3 | 6 | 1 / 1.1 | 19% / 24% | 67% / 59% |
| raid 1 | 6 | 1 / 0.8 | 78% / 80% | 0% / 0% |
| raid 2 | 5 | 1 / 1.1 | 82% / 83% | 0% / 0% |
| raid 3 | 3 | 0 / 0.3 | 62% / 79% | 0% / 0% |
| boss 1 | 14 | 2 / 2.6 | 32% / 29% | 29% / 38% |
| boss 2 | 9 | 0 / 2.1 | 29% / 30% | 22% / 43% |
| boss 3 | 1 | 0 / 0.7 | 20% / 73% | 0% / 4% |
| titan 1 | 2 | 0 / 0.2 | 71% / 81% | 0% / 0% |
| titan 2 | 1 | 1 / 0.1 | 100% / 77% | 0% / 4% |
| TOTAL A | 26 | 1 / 3.7 | 18% / 21% | 65% / 66% |
| TOTAL B | 106 | 6 / 7.1 | 23% / 19% | 61% / 73% |
| TOTAL C | 79 | 1 / 5.0 | 13% / 18% | 71% / 75% |
| TOTAL D | 97 | 3 / 2.3 | 9% / 8% | 82% / 88% |
| TOTAL todas | 308 | 11 / 18.2 | 16% / 16% | 71% / 78% |

## Derrotas observadas ÷ esperadas (margem de 95%)

| Fase | Carlos | Simulador esperado | Razão | Margem |
|---|---|---|---|---|
| A | 1 | 3,7 | 0,27 | 0,01 a 1,5 |
| B | 6 | 7,1 | 0,85 | 0,3 a 1,8 |
| C | 1 | 5,0 | 0,20 | 0,01 a 1,1 |
| D (endgame) | 3 | 2,3 | 1,3 | 0,3 a 3,8 |
| **Total** | **11** | **18,2** | **0,60** | **0,3 a 1,1** |

## Leitura

1. **Por luta, o simulador joga quase como o Carlos.** Rodadas perdidas: 16% contra 16%. Lutas sem perder rodada: 71% contra 78% (o simulador vence limpo até um pouco mais).
2. **Onde o Carlos é melhor:** nas lutas apertadas, sobretudo boss e ordem. Ele perde cerca de 40% menos confrontos (11 contra 18), mas a margem ainda inclui "nenhuma diferença".
3. **No endgame (D) não há diferença medível.** 3 derrotas contra 2,3 esperadas.
4. **O "simulador ~10 pontos pior" não se confirma luta a luta.** A diferença grande da 1ª vitória (run 7 do Carlos contra a run 15 a 18 do simulador) vem de outro lugar:
   - a árvore cresce mais rápido no humano (cerca de 2×, já registrado: 17 nós na run 8);
   - as escolhas da run (rota, compras, cartas).
   Aqui a árvore foi igualada, e a diferença por luta quase sumiu.
5. **"Mapas 1 e 2 fáceis" também aparece no simulador.** Batalha simples do mapa 1: Carlos 90% e simulador 95% de vitórias sem perder rodada. A sensação do Carlos é um fato do jogo, não um erro de leitura do simulador.

## Limites
- Amostra pequena: 11 derrotas humanas. Os números por célula são indicativos.
- Versões: o Carlos jogou na v57 e na v58; o simulador usa a v65. A base de combate é a mesma, mas houve ajustes de bosses.
- Decks: o Carlos usou os decks dele; o simulador usa a média de 10 decks.
