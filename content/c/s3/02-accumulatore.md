---
title: "Accumulare un risultato"
type: code
xp: 25
---

# Spiegazione
Un **accumulatore** parte da un valore iniziale e si aggiorna a ogni giro:

```c
int totale = 0;
for (int i = 1; i <= 3; i++) {
    totale += i;
}
```

# Esempio
```c
int prodotto = 1;
for (int i = 1; i <= 4; i++) prodotto *= i;
printf("%d\n", prodotto);
```

# Esercizio
Completa `int somma_pari(int n)`: la somma dei pari da 2 a n (passo `i += 2`).

# Codice
```c
#include <stdio.h>

int somma_pari(int n) {
    // scrivi qui
    return -1;
}

int main(void) {
    printf("%d\n", somma_pari(10));
    return 0;
}
```

# Test
```c
eq_int("fino a 10", somma_pari(10), 30);
eq_int("fino a 7", somma_pari(7), 12);
eq_int("fino a 1", somma_pari(1), 0);
```

# Suggerimenti
1. Parti da `int totale = 0;` e da `i = 2`.
2. Il passo è `i += 2`.

# Soluzione
```c
#include <stdio.h>

int somma_pari(int n) {
    int totale = 0;
    for (int i = 2; i <= n; i += 2) {
        totale += i;
    }
    return totale;
}

int main(void) {
    printf("%d\n", somma_pari(10));
    return 0;
}
```
