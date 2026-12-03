---
title: "Combinare condizioni"
type: code
xp: 25
---

# Spiegazione
`&&` (e), `||` (o), `!` (non):

```c
if (eta >= 12 && biglietto) { ... }
if (!piove) { ... }
```

# Esempio
```c
int pioggia = 0;
printf("%d %d\n", !pioggia, 1 && pioggia);
```

# Esercizio
Completa `int puo_entrare(int eta, int biglietto)`: 1 se l'età è almeno 12 **e** c'è il biglietto, oppure se l'età è almeno 65.

# Codice
```c
#include <stdio.h>

int puo_entrare(int eta, int biglietto) {
    // scrivi qui
    return -1;
}

int main(void) {
    printf("%d\n", puo_entrare(14, 1));
    return 0;
}
```

# Test
```c
eq_int("ragazzo con biglietto", puo_entrare(14, 1), 1);
eq_int("ragazzo senza", puo_entrare(14, 0), 0);
eq_int("bambino", puo_entrare(8, 1), 0);
eq_int("anziano", puo_entrare(70, 0), 1);
```

# Suggerimenti
1. Due casi uniti da `||`.
2. Il risultato dei confronti è già 1 o 0.

# Soluzione
```c
#include <stdio.h>

int puo_entrare(int eta, int biglietto) {
    return (eta >= 12 && biglietto) || eta >= 65;
}

int main(void) {
    printf("%d\n", puo_entrare(14, 1));
    return 0;
}
```
