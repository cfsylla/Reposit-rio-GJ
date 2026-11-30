#!/bin/bash
# Cadeia da noite (30/11): espera as medições, monta as tabelas do modelo e roda o otimizador.
cd /home/user/Reposit-rio-GJ; O=balance/out/endgame
until grep -q ALL_DONE $O/e16.log; do sleep 30; done
python3 balance/calibracao/curva_poder.py > balance/calibracao/curva_poder.md 2>&1
python3 balance/calibracao/modelo_dados.py > balance/calibracao/modelo_dados.txt 2>&1
X0=$(python3 -c "import json;h=json.load(open('balance/calibracao/modelo_dados.json'))['hoje'];print(f\"{h['k']},{h['g']},{h['W']},0.5\")")
python3 balance/calibracao/otimizar.py $X0 45 > balance/calibracao/otim.out 2>&1
echo NOITE_DONE >> balance/calibracao/otim.out
