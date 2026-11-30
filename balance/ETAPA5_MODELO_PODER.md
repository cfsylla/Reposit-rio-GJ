# Etapa 5: modelo de poder (proposta para avaliação, 30/11/2026)

**Nada foi rodado nem alterado.** Este documento descreve o modelo, os parâmetros e como seriam medidos.

## 1. A ideia em uma frase
Hoje a força do inimigo é **fixa** (fator do mapa × barreira × etapa). No modelo, ela passa a ser **uma razão do poder esperado do jogador naquele ponto da run e da carreira**:

> **força do inimigo = degrau do tipo de luta × poder esperado do jogador na camada × parte do poder da árvore**

Assim, "o jogo fica mais forte no ritmo em que o jogador fica mais forte" (decisão de 22/11) vira regra do motor, e não ajuste manual.

## 2. Os três componentes

### 2.1 Degrau do tipo de luta (a escada harmônica, embutida)
- Cada tipo de luta tem um degrau: simples = 0, elite = 1, ordem e raid = 2, boss = 3.
- Cada mapa soma 1 degrau: mapa 1 = 0, mapa 2 = +1, mapa 3 = +2.
- **Força relativa = g ^ (degrau do tipo + degrau do mapa)**, sendo **g** um único número (exemplo: 1,08 = +8% por degrau).
- O boss ganha ainda um fator de muro **W**.

Isso garante as regras do Carlos **por construção**, sem ajuste célula a célula:

| | Mapa 1 | Mapa 2 | Mapa 3 |
|---|---|---|---|
| Simples | g⁰ | g¹ | g² |
| Elite | g¹ | g² | g³ |
| Ordem e raid | g² | g³ | g⁴ |
| Boss | g³ × W | g⁴ × W | g⁵ × W |

- mapa 1 < mapa 2 < mapa 3 em cada tipo ✓
- simples < elite < ordem e raid < boss ✓
- diagonal: simples do mapa 2 = elite do mapa 1, e elite do mapa 2 = ordem do mapa 1 ✓

Os fatores próprios de cada boss continuam: eles só igualam os bosses do mesmo mapa entre si.

### 2.2 Poder esperado do jogador na camada (substitui a etapa e a entrada)
- É **medido**, não chutado. São retratos do time do jogador simulado em cada camada (unidades, níveis, fusões, relíquias), tirados de muitas runs.
- Cada retrato enfrenta um **inimigo de referência fixo** em várias escalas. A escala em que ele vence 50% das vezes é o poder dele (mesma lógica de uma nota Elo).
- Resultado: uma curva de crescimento do jogador ao longo das 45 camadas. O inimigo acompanha essa curva.
- **Acaba o serrote** (pico na entrada, queda logo depois). A dificuldade vira uma rampa que segue o jogador.

### 2.3 Parte do poder da árvore (liga a dificuldade à carreira)
- O mesmo método mede quanto a árvore fortalece o jogador (0, 10, 20, 30, 45 e 60 nós).
- O inimigo acompanha só uma **fração α** desse ganho. Exemplo: α = 0,5 significa que, se a árvore deixa o jogador 20% mais forte, o inimigo sobe 10%.
- **Por que não 100%:** se o inimigo acompanhar tudo, comprar nós deixa de ser sentido como progresso. É a crítica clássica a jogos que escalam o mundo com o nível do jogador. Com α < 1, a árvore continua valendo, mas o mapa 1 deixa de virar passeio.
- Não há condição do tipo "a partir do mapa 2": vale sempre, proporcional à árvore.

## 3. Parâmetros (só 4)

| Parâmetro | O que controla | Hoje equivale a |
|---|---|---|
| **k** | Nível geral (o ponto de partida) | Fator do mapa 1 |
| **g** | Tamanho do degrau, tanto entre tipos de luta quanto entre mapas | Fatores dos mapas 2 e 3 e barreiras |
| **W** | Altura do muro do boss | Fator de luta de boss |
| **α** | Quanto o inimigo acompanha a árvore | Não existe hoje |

Hoje são mais de 15 números soltos (3 fatores de mapa, 12 barreiras, a etapa), além dos desafios. **No modelo são 4.**

## 4. O que muda e o que fica

| Sai | Entra | Fica igual |
|---|---|---|
| Fator do mapa (1 / 1,16 / 1,235) | Degraus g | Fatores próprios de cada boss (igualam os bosses de um mesmo mapa) |
| Barreiras de entrada, ordem e boss | Degraus g e muro W | Regra das raids e dos Titãs (1 vitória antes de 5 derrotas) e a mecânica própria deles |
| Etapa 0,80 + 0,02 por luta | Curva medida do jogador | Desafios e vantagens do endgame (escala de 1% por desafio inclusive) |
| Nada ligava a dificuldade à árvore | α | Decks inimigos, IA, relíquias e níveis das elites |

## 5. Como os números seriam encontrados (etapas 6 e 7)
1. **Medir uma vez:** a curva do jogador por camada e o ganho da árvore. Duelos de referência, sem mexer no jogo.
2. **Otimizar:** um algoritmo procura k, g, W e α que batam ao mesmo tempo os alvos já decididos:
   - jogo base (simulador, com a calibração da etapa 4): árvore vazia com 5% a 10% de vitória; 20 a 30 nós com 40% a 50%; 30 nós com 50% a 60%;
   - endgame: 40% a 70% de vitória em todos os níveis;
   - forma da curva: o boss concentra a maior parte das derrotas; a batalha simples quase nunca mata, mas pode; derrotas no mapa 1 no início da carreira.
3. **Validar:** playtest do Carlos. Só reabre se cair fora das faixas.

## 6. Riscos e como tratar

| Risco | Tratamento |
|---|---|
| O jogo base, que já foi aprovado, mudar | O otimizador tem como restrição reproduzir o jogo base de hoje (1ª vitória por volta da run 7 no humano). O ganho principal fica nos mapas já liberados e no endgame |
| A árvore perder a graça | α < 1. O valor é escolhido pelo otimizador, dentro de uma faixa que o Carlos aprova |
| A curva medida depender da política do simulador | A calibração mostrou que, por luta, o simulador joga como o Carlos. A curva é medida com a árvore igualada |
| Raids não se encaixarem | Mantêm o sistema próprio. Só o fator delas passa a seguir o degrau de ordem |

## 7. Decisões que o Carlos precisa tomar
1. Aprovar a ideia do modelo (seções 1 e 2).
2. Faixa aceitável de **α**. Sugestão: 0,3 a 0,7 (o inimigo acompanha entre 30% e 70% do ganho da árvore).
3. Se o jogo base de hoje deve ser preservado como restrição (recomendado, porque já foi aprovado).

## 8. Decisões do Carlos (30/11)
- Modelo aprovado.
- **α entre 0,3 e 0,7.**
- **Jogo base de hoje preservado como restrição** do otimizador.
