# esercizio_wait_exit2
# ES03.4 - Calcolo parallelo con due processi figli
import os
import sys

num1 = 6
num2 = 7

pid1 = os.fork()

if pid1 == 0:
    sys.exit(num1 * num2)

pid2 = os.fork()

if pid2 == 0:
    sys.exit(num1 + num2)

for i in range(2):
    pid_figlio, status = os.wait()
    if pid_figlio == pid1:
        print("Moltiplicazione, exit status:", status >> 8)
    else:
        print("Somma, exit status:", status >> 8)
