#!/bin/bash
# Depois do otimizador: validação das 3 melhores combinações com amostra grande.
cd /home/user/Reposit-rio-GJ
until grep -q NOITE_DONE balance/calibracao/otim.out 2>/dev/null; do sleep 30; done
python3 balance/calibracao/validar.py > balance/calibracao/valid.out 2>&1
