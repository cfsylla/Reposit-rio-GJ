#!/bin/bash
# Níveis de IA inimiga (29/11): escada do endgame (= e9 com IA) e jogo base com 1, 2 e 3 mapas liberados.
cd "$(dirname "$0")/../.."; O=balance/out/endgame
GJ_ROOT=game_v65_teste balance/sim/eg-batch.sh $O/e12_jobs.txt $O/e12_ref
GJ_ROOT=game_v65_teste GJ_MAPS=1 balance/sim/eg-batch.sh $O/e13_m1_jobs.txt $O/e13_ref
GJ_ROOT=game_v65_teste GJ_MAPS=2 balance/sim/eg-batch.sh $O/e13_m2_jobs.txt $O/e13_ref
GJ_ROOT=game_v65_teste GJ_MAPS=3 balance/sim/eg-batch.sh $O/e13_m3_jobs.txt $O/e13_ref
echo ALL_DONE $(date +%T)
