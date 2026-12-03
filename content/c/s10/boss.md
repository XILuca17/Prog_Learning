---
title: "Boss: il computer di bordo"
type: boss
xp: 120
---

# Spiegazione
L'ultimo boss di C controlla l'astronave, bit per bit.

# Esempio
```c
#include <stdio.h>

int main(void) {
    // scrivi qui
    return 0;
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```c
#include <stdio.h>

// scrivi qui il tipo Sistema e le funzioni

int main(void) {
    printf("computer di bordo\n");
    return 0;
}
```

# Fase 1
Definisci `typedef enum { MOTORE = 1, SCUDI = 2, RADAR = 4, LUCI = 8 } Sistema;` e scrivi `int accendi(int stato, Sistema s)`, `int spegni(int stato, Sistema s)` e `int attivo(int stato, Sistema s)`.

# Test 1
```c
int st = 0;
st = accendi(st, MOTORE);
st = accendi(st, RADAR);
eq_int("stato", st, 5);
check("radar", attivo(st, RADAR), "il radar è acceso");
st = spegni(st, MOTORE);
eq_int("spento", st, 4);
check("scudi spenti", !attivo(st, SCUDI), "gli scudi sono spenti");
```

# Suggerimenti 1
1. `stato | s` accende.
2. `stato & ~s` spegne; `(stato & s) != 0` controlla.

# Fase 2
Scrivi `int esegui(int stato, int (*comandi[])(int, Sistema), const Sistema bersagli[], int n)`: applica in ordine n comandi, ognuno al suo sistema, e restituisce lo stato finale.

# Test 2
```c
int (*cmd[])(int, Sistema) = {accendi, accendi, spegni};
Sistema b[] = {SCUDI, LUCI, SCUDI};
eq_int("sequenza", esegui(0, cmd, b, 3), 8);
```

# Suggerimenti 2
1. `stato = comandi[i](stato, bersagli[i]);`
2. Un array di puntatori a funzione si usa come un array normale.

# Fase 3
Scrivi `int conta_attivi(int stato)`: quanti dei 4 sistemi sono accesi.

# Test 3
```c
eq_int("tutti", conta_attivi(15), 4);
eq_int("due", conta_attivi(MOTORE | LUCI), 2);
eq_int("nessuno", conta_attivi(0), 0);
```

# Suggerimenti 3
1. Conta i bit accesi.
2. Oppure prova i 4 sistemi con `attivo`.

# Suggerimenti
1. `stato | s` accende.
2. `stato & ~s` spegne; `(stato & s) != 0` controlla.

# Soluzione
```c
#include <stdio.h>

typedef enum { MOTORE = 1, SCUDI = 2, RADAR = 4, LUCI = 8 } Sistema;

int accendi(int stato, Sistema s) {
    return stato | s;
}

int spegni(int stato, Sistema s) {
    return stato & ~s;
}

int attivo(int stato, Sistema s) {
    return (stato & s) != 0;
}

int esegui(int stato, int (*comandi[])(int, Sistema), const Sistema bersagli[], int n) {
    for (int i = 0; i < n; i++) stato = comandi[i](stato, bersagli[i]);
    return stato;
}

int conta_attivi(int stato) {
    int c = 0;
    for (int b = 1; b <= 8; b <<= 1) c += attivo(stato, b);
    return c;
}

int main(void) {
    printf("%d\n", conta_attivi(MOTORE | LUCI));
    return 0;
}
```
