---
title: "Funzioni void"
type: code
xp: 25
---

# Spiegazione
Una funzione che non restituisce niente ha tipo `void`: fa qualcosa (ad esempio stampa) e basta.

```c
void saluta(const char *nome) {
    printf("Ciao %s!\n", nome);
}
```

`%s` è il segnaposto per il testo.

# Esempio
```c
void linea(int n) {
    for (int i = 0; i < n; i++) printf("-");
    printf("\n");
}
```

# Esercizio
Scrivi `void cornice(int n)` che stampa una riga di n `#`, e in `main` chiamala con 3, 5 e 1.

# Codice
```c
#include <stdio.h>

int main(void) {
    // scrivi qui
    return 0;
}
```

# Output atteso
```
###
#####
#
```

# Suggerimenti
1. `void cornice(int n) { ... }` con un `for`.
2. Nel `main`: `cornice(3); cornice(5); cornice(1);`

# Soluzione
```c
#include <stdio.h>

void cornice(int n) {
    for (int i = 0; i < n; i++) {
        printf("#");
    }
    printf("\n");
}

int main(void) {
    cornice(3);
    cornice(5);
    cornice(1);
    return 0;
}
```
