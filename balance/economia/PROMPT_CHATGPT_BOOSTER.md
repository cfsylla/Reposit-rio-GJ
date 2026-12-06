Oi! Seguem as mudanças aprovadas por mim na economia dos boosters. Pode implementar no jogo. Não publique sem a minha autorização.

## 1. Preço do booster: 7 → 25 diamantes

- Vale para **todos os 14 boosters**.
- Atualize o botão "Comprar e abrir" e qualquer texto que mostre o preço.

## 2. Heróis lendários nos boosters de facção

### Quais boosters

Só os **5 boosters de facção**. Cada um passa a incluir os heróis da sua facção:

| Booster | Heróis que entram |
|---|---|
| Dawnward Order (`bst_dawnward`) | Marshal (`hero_ib_marshal`), First Wayfarer (`hero_ib_wayfarer`) |
| Legends of the East (`bst_east`) | Shogun (`hero_ib_shogun`) |
| Frontier & Free Seas (`bst_frontier`) | Frontier Legend (`hero_ib_gunslinger`), Pirate Queen (`hero_ib_piratequeen`) |
| Verdant & Arcane (`bst_verdant_arcane`) | Hart Lord (`hero_ib_hartlord`), Grand Oracle (`hero_ib_oracle`) |
| Northern Wilds (`bst_northern`) | Runic Jarl (`hero_ib_jarl`) |

Os boosters mistos por papel (Iron Wall, Heavy Hitters, Sharpshooters, Hunters & Raiders, Mystic Support) e os de ordem (Goblin Raiders, Shadows & Stone, Wild Hearts, Elven Courts) **não** recebem heróis.

### Quem pode sair

Um herói só entra no sorteio se o jogador **já tem acesso às cartas de boss da ordem dele**, ou seja, já venceu o True Boss daquela ordem (`bossCardProgress.access`). Os 8 heróis acima são da Grand Union (`ironbound`).

- O jogador **não precisa** ter vencido o boss daquele herói. O booster antecipa a carta, mas não fura a regra de acesso pelo True Boss.
- **Sem acesso:** o herói fica fora do sorteio e não aparece na tela "Ver cartas e chances". Isso segue a regra de não expor conteúdo ainda não descoberto.

### Chance

A lendária passa a ter **0,5% por carta**, tirados das comuns:

| Raridade | Hoje | Novo (com herói elegível no booster) |
|---|---|---|
| Comum | 65% | **64,5%** |
| Incomum | 23% | 23% |
| Rara | 10% | 10% |
| Ultra rara | 2% | 2% |
| Lendária | 0% | **0,5%** |

**Regras do sorteio:**
- Continua igual: sorteia a raridade de cada uma das 4 cartas e depois uma carta daquela raridade dentro do booster.
- Quando o booster tem mais de um herói elegível, eles dividem os 0,5%.
- **Sem herói elegível** (sem acesso, ou booster sem herói): as chances ficam **exatamente como hoje** (65 / 23 / 10 / 2).
- As raridades que faltam num booster continuam redistribuídas como hoje.

**Conferência:** com 0,5% por carta, sai cerca de 1 lendária a cada 50 boosters. A compra direta do herói continua custando 50 diamantes.

### Cópias repetidas de herói

- O custom deck continua aceitando **1 cópia** de cada herói.
- As cópias extras que saírem em boosters ficam guardadas na coleção.
- **Não converter automaticamente** em nada. Mais tarde vou fazer uma tela de cosméticos que troca cartas por Essência, com quantidade por raridade. Ela não faz parte deste pedido.

## 3. Tela "Ver cartas e chances"

- Mostrar a linha **Lendária 0,50%** e a chance de cada herói elegível, no mesmo formato das outras cartas.
- **Sem herói elegível:** Lendária 0,00% (como hoje). O herói não aparece.

## 4. Testes que espero

1. Os 14 boosters custam 25 diamantes; com 24 diamantes não abre.
2. **Sem acesso à Grand Union:**
   - o booster Dawnward nunca entrega herói (por exemplo, 100.000 sorteios com seed fixa);
   - as chances mostradas são 65 / 23 / 10 / 2.
3. **Com acesso:**
   - em 1.000.000 de cartas sorteadas no booster Dawnward, a lendária sai perto de 0,5% (entre 0,45% e 0,55%);
   - Marshal e First Wayfarer saem em proporções parecidas;
   - as comuns somam perto de 64,5%.
4. Os boosters mistos e de ordem nunca entregam herói, com ou sem acesso.
5. Herói tirado no booster entra na coleção e pode ser usado em 1 cópia no custom deck. A 2ª cópia fica na coleção e o deck continua recusando 2 cópias.
6. O resto do jogo não muda: preços das cartas avulsas, catálogo e regra das cartas de boss.

Me devolva o que mudou (arquivos e trechos) e o resultado dos testes.
