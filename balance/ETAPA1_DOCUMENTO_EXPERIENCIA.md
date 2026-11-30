# Etapa 1: documento de experiência (fechado, 30/11/2026)

Montado a partir das decisões já registradas pelo Carlos. Cada item traz a fonte.

## 1. Princípio geral
- "As mecânicas se sobrepõem, mantendo a dificuldade dentro da margem aceitável, com um desafio gratificante de vencer e o jogo divertido. **Não pode ficar nem impossível nem muito fácil.**" (chat, 22/11)
- "O jogo fica mais forte no ritmo em que o jogador fica mais forte, para manter o jogo balanceado." (chat, 22/11, sobre a escala geral)
- Sem tetos e sem condições do tipo "vale a partir do mapa 2". (chat, 23/11)

## 2. Fases da carreira

| Fase | Marco | O que foi decidido | Fonte |
|---|---|---|---|
| Jogo base: 1ª vitória | Run 7 a 11, cerca de 2h30 a 3h30 de jogo, árvore com 17 a 21 nós | Jogo base "bem balanceado". Atrasar um pouco a 1ª vitória é aceitável, porque ela acontece antes do esperado | BALANCEAMENTO_FINAL §1; chat, 23/11 |
| Jogo base: meta original | 1ª vitória entre as runs 15 e 20 | Mantida na R3. O simulador mira na run 15 a 18 (é um jogador que não aprende) | DECISOES_R3; BALANCEAMENTO_FINAL §1 |
| Jogo base: metas do simulador | Árvore vazia: 5% a 10% de vitória. 20 a 30 nós: 40% a 50%. 30 nós: 50% a 60% | Aprovadas | RELATORIO_11; DECISOES_R3 |
| Duração de uma run | Derrota no mapa 1: 5 a 15 min. Mapa 2: 15 a 35 min. Run completa: 35 a 45 min | Observado e aceito | BALANCEAMENTO_FINAL §1 |
| Endgame: início | Na 1ª vitória, com 17 a 21 nós | "O começo do endgame não pode ser fácil demais" | DECISOES_ENDGAME §1; chat, 22/11 |
| Endgame: ritmo | Cerca de 100 de XP por run vencida; árvore completa em cerca de 15 runs vencidas; 1 nível de desafio a cada 1 a 3 runs | Observado | DECISOES_ENDGAME §1 |
| Endgame: alvo | **40% a 70% de vitória do humano** em todos os níveis | Decidido | chat, 23/11 |

## 3. Escada de dificuldade (regras do Carlos, 23/11)
1. **Entre mapas:** a mesma luta é sempre mais difícil no mapa 2 do que no mapa 1, e no mapa 3 do que no mapa 2.
2. **Dentro do mapa:** simples < elite < ordem e raid < boss.
3. **Diagonal harmônica:** simples do mapa 2 ≈ elite do mapa 1; elite do mapa 2 ≈ ordem do mapa 1.
4. **Mapas 1 e 2 depois de liberados:** devem continuar sendo um desafio, "sem deixar chato passar pelo mapa 1 e 2 de novo".
5. **Mais risco, mais recompensa:** quem aceita mais desafio (elites, relíquias amaldiçoadas) arrisca a run para ganhar mais.

## 4. O que os playtests mostraram (situação atual, não é alvo)
- **Jogo base (campanhas C1, C3 e C4):** a maioria das runs termina no mapa 1 (12 de 32: boss do mapa 1, sobretudo o Imperador Orc, ordens, raids e Titã). Depois vêm o mapa 2 (7) e o mapa 3 (3).
- **Raids e Titãs:** toda derrota nelas foi por 0×5. É a barreira mais dura e ainda não foi revisada.
- **Endgame:** "Foi muito fácil até o boss do mapa 2. No mapa 3 senti uma escalada de dificuldade." As derrotas aconteceram na entrada do mapa 3.

## 5. Respostas do Carlos (30/11)
- **Boss = muro.** É o ponto onde a maior parte das runs deve terminar.
- **A batalha simples pode derrubar uma run mal montada** (rara, mas possível).
- **As derrotas no mapa 1 no início são desejadas:** é a fase de aprendizado, com a árvore menos avançada.

## 6. Regras que o modelo precisa respeitar
- **Raids e Titãs:** para vencer, basta ganhar **uma** rodada antes de perder 5. Perder rodadas é normal; derrota no confronto = 0×5. A medida certa é a chance de perder o confronto inteiro, não a de perder rodadas.
- **Árvore de skills:** o jogador fica mais forte a cada run (XP → nós). O alvo é sempre **por fase da carreira (estado da árvore)**, nunca fixo. Referências: 0 a 10 nós no início; 17 a 21 nós na 1ª vitória; cerca de 15 runs vencidas depois para chegar aos 60 nós.
