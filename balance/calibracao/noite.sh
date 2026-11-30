#!/bin/bash
cd /home/user/Reposit-rio-GJ
X0=$(python3 -c "import json;h=json.load(open('balance/calibracao/modelo_dados.json'))['hoje'];print(f\"{h['k']},{h['g']},{h['W']},0.5\")")
python3 balance/calibracao/otimizar.py $X0 45 >> balance/calibracao/otim.out 2>&1
echo NOITE_DONE >> balance/calibracao/otim.out
