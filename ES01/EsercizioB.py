# EsercizioB
# ES01.6 - Esercizio B: EsercizioB.py
import os

def main():
    b= 10
    h= 5
    ris = 0
    print(f"Inizio programma con il pid del padre che è: {os.getpid()}")
    pid = os.fork()
    if pid == 0:
        ris = 2 * (b+h)
        print(f"Processo Figlio il pid è: {os.getpid()} dato il perimetro (base*altezza) che è: {ris}")
    elif pid > 0:
        ris = (b*h)
        print(f"Processo Padre il pid è: {os.getpid()} data l'area (base+altezza) che è: {ris}")
    else:
        print(f"Errore nella creazione del processo Figlio")

    print(f"Esecuzione terminata con pid: {os.getpid()}")

if __name__ == "__main__":
    main()
