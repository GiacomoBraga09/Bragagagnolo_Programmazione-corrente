# esercizio_exec_lanciatore
# ES04.2 - Exec: esercizio_exec_lanciatore.py
import os

pid = os.fork()

if pid == 0:
    os.execl("/usr/bin/python3", "python3", "esercizio_exec_somma.py", "15", "27")
else:
    os.wait()
    print("Calcolo completato")
