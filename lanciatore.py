import os

pid = os.fork()

if pid == 0:
    os.execl("/usr/bin/python3", "python3", "somma.py", "15", "27")
else:
    os.wait()
    print("Calcolo completato")
