// esercizio_exec
// ES04.1 - Exec: esercizio_exec.c
#include <stdlib.h>   // exit
#include <stdio.h>    // printf
#include <unistd.h>   // getpid, getppid, fork, execl
#include <sys/wait.h> // wait (AGGIUNTO)

int main(int argc, char *argv[]) 
{
  printf("\n[INIZIO] - Prima della fork - pid=%d, pid padre=%d\n\n", getpid(), getppid());

  int pid = fork();
  if (pid == 0) { // Processo figlio 
    printf("[Figlio] - pid=%d, pid padre=%d\n", getpid(), getppid());
    execl("/bin/ls", "ls", "-a", NULL); // Sostituito (char *)0 con NULL
    
    // Eseguito solo se execl fallisce
    perror("exec fallita");
    exit(112);
  } else if (pid > 0) { // Processo padre
    int wait_status, wait_status_high, wait_status_low;
    int wait_retvalue;
    
    wait_retvalue = wait(&wait_status);
    wait_status_high = wait_status >> 8;
    wait_status_low = wait_status & 0xFF;
    
    printf("\n[Padre] - wait_retvalue=%d, wait_status_high=%d, wait_status_low=%d\n", wait_retvalue, wait_status_high, wait_status_low);
  } else { // (pid < 0) Errore nella creazione del processo 
    perror("Creazione fallita");
    exit(1);
  }

  printf("[FINE] - Termine del processo con pid=%d avente pid padre=%d\n", getpid(), getppid());
  exit(0);
}
