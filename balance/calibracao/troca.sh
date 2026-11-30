#!/bin/bash
cd /home/user/Reposit-rio-GJ
until grep -q VALID2_DONE balance/calibracao/valid2.out; do sleep 60; done
python3 balance/calibracao/validar2.py ev002 > balance/calibracao/valid2b.out 2>&1
echo VALID2B_DONE >> balance/calibracao/valid2b.out
