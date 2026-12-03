---
title: "Boss: il negozio di pozioni"
type: boss
xp: 120
---

# Spiegazione
Il primo boss controlla i conti.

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

// scrivi qui le funzioni

int main(void) {
    printf("negozio aperto\n");
    return 0;
}
```

# Fase 1
Scrivi `int totale(int prezzo, int quantita)`.

# Test 1
```c
eq_int("totale", totale(12, 5), 60);
```

# Suggerimenti 1
1. `return prezzo * quantita;`
2. Il tipo restituito è `int`.

# Fase 2
Scrivi `int monete20(int resto)` (quante monete da 20) e `int avanzo(int resto)`.

# Test 2
```c
eq_int("monete 40", monete20(40), 2);
eq_int("avanzo 40", avanzo(40), 0);
eq_int("monete 47", monete20(47), 2);
eq_int("avanzo 47", avanzo(47), 7);
```

# Suggerimenti 2
1. Divisione intera per 20.
2. Il resto con `%`.

# Fase 3
Scrivi `double prezzo_scontato(int prezzo, int sconto)` (sconto in percentuale).

# Test 3
```c
eq_double("20%", prezzo_scontato(50, 20), 40.0);
eq_double("15%", prezzo_scontato(10, 15), 8.5);
```

# Suggerimenti 3
1. `prezzo * (100 - sconto) / 100.0`
2. Usa `100.0` per avere la virgola.

# Suggerimenti
1. `return prezzo * quantita;`
2. Il tipo restituito è `int`.

# Soluzione
```c
#include <stdio.h>

int totale(int prezzo, int quantita) {
    return prezzo * quantita;
}

int monete20(int resto) {
    return resto / 20;
}

int avanzo(int resto) {
    return resto % 20;
}

double prezzo_scontato(int prezzo, int sconto) {
    return prezzo * (100 - sconto) / 100.0;
}

int main(void) {
    printf("%d\n", totale(12, 5));
    return 0;
}
```
