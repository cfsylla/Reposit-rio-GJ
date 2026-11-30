#!/bin/bash
# Etapa 6 (30/11): duelos de referência. Curva de poder do jogador por camada e por estado da árvore (runs com --forcewin, só medição).
cd "$(dirname "$0")/../.."; O=balance/out/endgame
GJ_DUEL=12 GJ_ROOT=game_v65_teste GJ_MAPS=3 balance/sim/eg-batch.sh $O/e15_jobs.txt $O/e15_ref
echo ALL_DONE $(date +%T)
