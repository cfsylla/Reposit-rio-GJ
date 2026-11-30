#!/bin/bash
# Etapa 6b (30/11): margem real do jogador contra o inimigo real de cada luta (duelo "real"), árvores de 10, 20 e 30 nós.
cd "$(dirname "$0")/../.."; O=balance/out/endgame
until grep -q ALL_DONE $O/e15.log; do sleep 20; done
GJ_DUEL_REAL=12 GJ_ROOT=game_v65_teste GJ_MAPS=3 balance/sim/eg-batch.sh $O/e16_jobs.txt $O/e16_ref
echo ALL_DONE $(date +%T)
