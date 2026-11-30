# Etapa 2: tabela alvo (proposta para aprovação, 30/11/2026)

Traduz o documento da etapa 1 em números. **Nada foi simulado.** Os alvos são para o **jogador humano**; a correção para o simulador vem na etapa 4.

**Medida:** chance de **perder o confronto inteiro**, por tipo de luta.
- Raid e Titã: perder = 0×5 (basta 1 vitória para vencer).
- Batalha simples: rara, mas possível.
- Boss: é o muro, onde a maior parte das runs termina.

## Fases da carreira (pelo estado da árvore)

| Fase | Quando | Árvore |
|---|---|---|
| A. Aprendizado | Só o mapa 1 liberado | 0 a ~10 nós |
| B. Mapa 2 | Mapa 2 liberado | ~10 a 17 nós |
| C. Reta final | Mapa 3 liberado, até a 1ª vitória | 17 a 21 nós |
| D. Endgame | Da 1ª vitória em diante. A árvore cresce até 60 nós e os desafios compensam, então o alvo **não muda** entre os níveis | 20 a 60 nós |

## Alvo: chance de perder o confronto (%)

**Fase A**
| | Mapa 1 |
|---|---|
| Simples | 0,8 |
| Elite | 2,5 |
| Ordem e raid | 4 |
| Boss | 40 |

**Fase B**
| | Mapa 1 | Mapa 2 |
|---|---|---|
| Simples | 0,3 | 1,2 |
| Elite | 1,2 | 2,5 |
| Ordem e raid | 2,5 | 4 |
| Boss | 15 | 30 |

**Fase C**
| | Mapa 1 | Mapa 2 | Mapa 3 |
|---|---|---|---|
| Simples | 0,2 | 0,8 | 1,5 |
| Elite | 0,8 | 1,5 | 3 |
| Ordem e raid | 1,5 | 3 | 5 |
| Boss | 10 | 20 | 35 |

**Fase D (endgame, todos os níveis)**
| | Mapa 1 | Mapa 2 | Mapa 3 |
|---|---|---|---|
| Simples | 0,2 | 0,5 | 1 |
| Elite | 0,5 | 1 | 2 |
| Ordem e raid | 1 | 2 | 3 |
| Boss | 6 | 12 | 25 |

Regras do Carlos que a tabela cumpre:
- mapa 1 < mapa 2 < mapa 3 em cada tipo de luta;
- simples < elite < ordem e raid < boss em cada mapa;
- diagonal: simples do mapa 2 = elite do mapa 1, e elite do mapa 2 = ordem do mapa 1 (o mesmo vale do mapa 2 para o mapa 3).

## O que a tabela produz numa run (conta direta, sem simulação)

Hipótese: por mapa, 6 lutas de simples ou elite (cerca de 1,5 elite; 3,5 no endgame, por causa do Mais Elites), 2 de ordem ou raid e 1 boss.

| Fase | Passa / vence | Derrotas no boss | Conferência com as decisões |
|---|---|---|---|
| A | 51% vencem o boss do mapa 1 | 70% das derrotas | Mapa 2 liberado em cerca de 2 runs; derrotas no mapa 1 = aprendizado ✓ |
| B | 46% vencem o boss do mapa 2 | 62% | Mapa 3 liberado em cerca de 2 runs ✓ |
| C | 32% vencem a run | 61% | 1ª vitória em cerca de 3 runs depois do mapa 3, ou seja, na run 7 a 11 ✓ |
| D | 47% vencem a run | 58% | Dentro do alvo de 40% a 70%; o começo do endgame não fica fácil ✓ |

## Tolerância e regras de decisão (etapa 3, proposta)
- **Célula aceita:** entre metade e 1,5× o alvo (exemplo: boss do mapa 3 na fase D entre 12,5% e 37,5%).
- **Run aceita:** dentro de ±10 pontos do resultado da tabela acima.
- **Fora da faixa:** ajusta só o parâmetro daquela célula. Não se mexe em nenhuma célula que está dentro da faixa.
