# Pesquisa: métodos de balanceamento para o Grand Journey (30/11/2026)

Objetivo: sair da espiral de propostas e medições. Pesquisa em livros, teses, artigos e textos de desenvolvedores.

Ressalva: parte das fontes foi lida só pelo resumo das buscas, não no texto integral.

## 1. Referências encontradas

### Livros
| Obra | O que traz para nós |
|---|---|
| Schreiber & Romero, *Game Balance* (CRC Press, 2021). Base: o curso *Game Balance Concepts* | Curvas de custo e de progressão. No PvE, o poder absoluto do jogador sempre sobe; o que se desenha é o poder **relativo** ao desafio. [Editora](https://www.routledge.com/Game-Balance/Schreiber-Romero/p/book/9781315156422), [artigo sobre curvas de poder](https://gamedeveloper.com/design/the-3-ways-power-curves-impact-progression) |
| Adams & Dormans, *Game Mechanics: Advanced Game Design* (2012) | Modelar a economia interna (fontes, drenos, ciclos de realimentação) e simular antes de ajustar. Ferramenta Machinations. Tem exemplo de "desafio escalonado". [Capítulo 5](https://www.oreilly.com/library/view/game-mechanics-advanced/9780132946728/ch05.html) |
| Derek Yu, *Spelunky* (Boss Fight Books) | A dificuldade serve à experiência, não é o objetivo. O design "espinhoso" (desafio) e o "macio" (conforto, progresso) convivem. Não facilitar cedo demais. [Livro](https://mitpressbookstore.mit.edu/book/9781940535111), [PC Gamer](https://pcgamer.com/playing-difficult-games-is-like-eating-spicy-food-says-spelunky-creator) |

### Teses e dissertações
| Trabalho | O que traz |
|---|---|
| Jenova Chen, *Flow in Games* (mestrado, USC, 2006) | Zona de fluxo entre desafio e habilidade. Defende que o **jogador escolha** a dificuldade, em vez de ajuste escondido. [Artigo ACM](https://khoury.northeastern.edu/~lieber/courses/csu670/f08/materials/p31-chen-flow-in-games.pdf) |
| Robin Hunicke, sistema Hamlet (Northwestern) | Ajuste dinâmico que intervém o mínimo, mantendo o jogo previsível. [PDF](https://users.cs.northwestern.edu/~hunicke/pubs/Hamlet.pdf) |
| Guillaume Levieux, *Mesure de la difficulté dans les jeux vidéo* (doutorado, CNAM, 2011), e Aponte, Levieux & Natkin (2011) | **Definição formal: dificuldade = probabilidade de falhar num desafio.** O jogo é decomposto em desafios e habilidades, e cada desafio é medido. [Artigo](https://hal.science/hal-01125929) |
| *A Game Balance Optimization Framework* (mestrado, Aalborg) | Automatizar o balanceamento com simulação e otimização. Cita a Square Enix usando algoritmo genético para balancear um autobattler (Grimms Notes Repage). [PDF](https://projekter.aau.dk/projekter/files/536736909/MasterThesis_PatrickAndersen_20184319.pdf) |
| *Auto Chess Game Balance* (DiVA, Suécia) | Como mudanças em sinergias alteram as decisões dos jogadores. [PDF](https://www.diva-portal.org/smash/get/diva2:1980319/FULLTEXT02.pdf) |
| Simulador de autobattler com agente MuZero (graduação, LUT, Finlândia) | Simulador rápido como base do balanceamento. [PDF](https://lutpub.lut.fi/bitstream/handle/10024/167789/BachelorThesis_Wenyue_Zhang.pdf) |
| *Procedural, Player-Centric Game Balancing* (UC Santa Cruz) e dissertação da Univ. de Washington | Estimar o balanceamento sem jogadores, por simulação. [UCSC](https://escholarship.org/uc/item/97z569b3) |
| TCCs e dissertações no Brasil: UnB 2019 (roguelike), USP/IME (progressão simulada em Python), UnB PPGI (ajuste dinâmico), UFPE (dificuldade de quests) | Material em português. [UnB roguelike](https://bdm.unb.br/bitstream/10483/26993/1/2019_PedroDeAlmeidaMarques_tcc.pdf), [USP](https://bccdev.ime.usp.br/tccs/2020/henriquecerq/documents/tese.pdf), [UnB ajuste dinâmico](https://bdm.unb.br/bitstream/10483/25257/1/2019_IsaacMoreira_WagnerAlberto_tcc.pdf), [UFPE](https://repositorio.ufpe.br/handle/123456789/11405?mode=full) |

### Artigos acadêmicos (robôs de teste e otimização)
| Trabalho | O que traz |
|---|---|
| Gudmundsson et al., *Human-Like Playtesting with Deep Learning* (King, Candy Crush, 2018) | Robô treinado em jogadas humanas prevê a dificuldade (taxa de sucesso humana) melhor que um robô "ótimo". [PDF](https://www.Gwern.net/doc/reinforcement-learning/imitation-learning/2018-gudmundsson.pdf) |
| *Predicting Game Difficulty and Churn Without Players* (Angry Birds Dream Blast) | **A taxa de vitória do robô sozinha prevê mal a humana**, principalmente nas fases avançadas; é preciso calibrar com outras estatísticas. [PDF](https://arxiv.org/pdf/2008.12937) |
| LUDUS: otimização para balancear cartas de autobattler (AAAI 2022) | Testes automáticos com busca global dos parâmetros. [PDF](http://cs.gettysburg.edu/~tneller/games/aiagd/papers/EAAI-00040-BudijonoN.pdf) |
| RuleSmith (2026) | Otimizador bayesiano ajusta 12 parâmetros até a simulação bater o alvo (50% ±5). [arXiv](https://arxiv.org/abs/2602.06232) |
| Politowski et al. (2023): agentes autônomos para avaliar balanceamento | Achar picos de dificuldade com robôs, complementando o teste humano. [arXiv](https://arxiv.org/abs/2304.08699) |
| Unity Game Simulation (caso real) | Busca com orçamento limitado: 5 combinações válidas achadas entre 22.000. [Blog](https://blog.unity.com/en/technology/over-the-past-year-unity-game-simulation-has-enabled-developers-to-balance-their-games) |

### Desenvolvedores e estúdios
| Fonte | O que traz |
|---|---|
| Mega Crit, *Slay the Spire: Metrics Driven Design and Balance* (GDC 2019) | Ciclo semanal com dados de jogadores (onde morrem, o que escolhem). O jogo é balanceado em torno de um nível de referência (Ascensão 4), e os níveis acima são passos pequenos e cumulativos. [GDC Vault](https://www.gdcvault.com/play/1025731/-Slay-the-Spire-Metrics), [vídeo](https://www.youtube.com/watch?v=7rqfbvnO_H0) |
| Riot, *Champion Balance Framework* (LoL) e Game Analysis Team (TFT) | **Limites objetivos definidos antes dos dados:** a ação de balanceamento é disparada por regras escritas, não por impressão. [Framework](https://www.leagueoflegends.com/en-us/news/dev/dev-champion-balance-framework/), [equipe de análise do TFT](https://teamfighttactics.leagueoflegends.com/en-au/news/dev/talking-tactics-game-analysis-team-gat/) |
| Supergiant, *Hades*: Heat / Pacto de Punição | Dificuldade escolhida pelo jogador, em modificadores pequenos somados. [RPG Site](https://rpgsite.net/feature/10287-hades-pact-of-punishment-heat-modifiers-and-how-to-maximize-your-rewards) |
| Monster Train: 25 níveis de Covenant | Escada fixa, passo a passo, que também funciona como trilha de recompensas. [Análise](https://medium.com/@gwenckatz/going-rogue-monster-train-de73fde50fea) |
| Super Auto Pets e Backpack Battles | Os inimigos são times reais de outros jogadores na mesma rodada, então a dificuldade se ajusta sozinha. [Wikipedia](https://en.wikipedia.org/wiki/Super_Auto_Pets), [PC Gamer](https://pcgamer.com/games/arrange-your-items-to-optimize-your-fights-in-asynchronous-autobattler-backpack-battles) |
| Discussões sobre curvas de poder e dificuldade | "Se o poder cresce mais rápido que a dificuldade, o jogo fica trivial; se cresce mais devagar, fica impossível." [Kill Ten Rats](https://www.killtenrats.com/2008/01/04/powerdifficulty-curves/) |

## 2. O que a literatura concorda (e onde nós erramos)

| Princípio | Fontes | Como estamos fazendo hoje |
|---|---|---|
| 1. Definir a experiência e a curva alvo **antes** de ajustar | Schreiber, Chen, Yu | O alvo mudou no caminho (30–60, depois 40–70) e não existe um alvo por tipo de luta ou mapa |
| 2. Separar e **modelar** o poder do jogador e o poder do inimigo; o que importa é a razão | Schreiber, Kill Ten Rats | Os fatores são fixos e ignoram a árvore e a carreira, por isso o mapa 1 vira passeio |
| 3. Dificuldade = probabilidade de falhar em cada desafio, medida desafio a desafio | Levieux, Aponte | Medimos a vitória da run inteira, que mistura tudo |
| 4. **Calibrar o robô contra humanos** antes de confiar nele | King, Angry Birds | Assumimos "10% pior" sem medir; os seus playtests contradizem o simulador nos mapas 1 e 2 |
| 5. Ajuste automático de poucos parâmetros até bater o alvo | Aalborg, LUDUS, RuleSmith, Unity | Os números são propostos à mão e o ciclo nunca fecha |
| 6. Regras de decisão escritas antes de ver os dados | Riot | Cada medição abre uma discussão nova |
| 7. Nível de referência fixo e passos pequenos acima dele | Slay the Spire, Hades, Monster Train | Já fazemos no endgame (escada 6×3) |
| 8. Validar com jogadores reais em ciclos curtos | Slay the Spire, Politowski | Seus playtests existem, mas não alimentam o modelo |

## 3. Protocolo proposto contra a espiral

| Etapa | Entrega | Quem decide |
|---|---|---|
| 1. Documento de experiência | Uma página: o que cada mapa e cada fase da carreira devem fazer sentir (1ª run, meio da carreira, pós-vitória, endgame) | Carlos |
| 2. Tabela alvo congelada | Probabilidade de derrota por tipo de luta, mapa e fase da carreira, com faixa de tolerância | Carlos |
| 3. Regras de decisão | Ex.: "fora da faixa por mais de X pontos → ajusta só o parâmetro Y". Escritas antes de medir | Carlos e Claude |
| 4. Calibração do simulador | Correção simulador → humano por tipo de luta, a partir dos saves (C1, C3, C4 e runs do endgame) | Claude mede |
| 5. Modelo de poder | Força do inimigo = razão alvo × poder esperado do jogador naquela camada e fase da carreira. Poucos parâmetros | Carlos aprova o modelo |
| 6. Otimização | O computador ajusta os parâmetros até a simulação calibrada bater a tabela | Automático |
| 7. Validação | Playtest; só reabre se cair fora da faixa pelas regras da etapa 3 | Carlos joga |

O que muda em relação a hoje: o Carlos decide o **alvo** e as **regras**, não os números. Os números saem do modelo e do otimizador.
