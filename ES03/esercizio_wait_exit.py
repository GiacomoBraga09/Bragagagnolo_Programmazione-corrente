# esercizio_wait_exit
# ES03.3 - Somma o prodotto con fork e wait
import os
import sys

num1 = 6
num2 = 7
ris = 0
operazione = 2

pid = os.fork()

if pid == 0:
    if operazione == 1:
        ris = num1 + num2
    else:
        ris = num1 * num2
    sys.exit(ris)
else:
    pid_figlio, status = os.wait()
    print("Exit status:", status >> 8)
