---
title: "Memoria tra le chiamate: static"
type: code
xp: 25
---

# Spiegazione
Una variabile locale normale "muore" alla fine della funzione. Se è `static`, invece, **conserva il valore** tra una chiamata e l'altra (e viene inizializzata una volta sola):

```c
int prossimo_id(void) {
    static int id = 0;
    id++;
    return id;
}
```

# Esempio
```c
void chiamata(void) {
    static int volte = 0;
    volte++;
    printf("chiamata %d\n", volte);
}
```

# Esercizio
Scrivi `int biglietto(void)` che restituisce 100 alla prima chiamata, poi 101, 102…

# Codice
```c
#include <stdio.h>

int biglietto(void) {
    // scrivi qui
    return 0;
}

int main(void) {
    printf("biglietteria aperta\n");
    return 0;
}
```

# Test
```c
int a = biglietto();
int b = biglietto();
int c = biglietto();
eq_int("primo", a, 100);
eq_int("secondo", b, 101);
eq_int("terzo", c, 102);
```

# Suggerimenti
1. `static int n = 100;`
2. `return n++;` restituisce n e poi lo aumenta.

# Soluzione
```c
#include <stdio.h>

int biglietto(void) {
    static int n = 100;
    return n++;
}

int main(void) {
    printf("biglietteria aperta\n");
    return 0;
}
```
