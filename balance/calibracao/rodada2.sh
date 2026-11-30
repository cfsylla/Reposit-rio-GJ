#!/bin/bash
cd /home/user/Reposit-rio-GJ
python3 balance/calibracao/otimizar2.py 75 >> balance/calibracao/otim2.out 2>&1
echo OTIM2_DONE >> balance/calibracao/otim2.out
python3 balance/calibracao/validar2.py > balance/calibracao/valid2.out 2>&1
echo VALID2_DONE >> balance/calibracao/valid2.out
