---
title: "Modificare le variabili di chi chiama"
type: code
xp: 25
---

# Spiegazione
I parametri sono copie, quindi una funzione non può cambiare le variabili di chi la chiama… a meno di ricevere il loro **indirizzo**:

```c
void azzera(int *n) {
    *n = 0;
}
int x = 5;
azzera(&x);   // ora x vale 0
```

# Esempio
```c
void raddoppia(int *n) {
    *n *= 2;
}
```

# Esercizio
Scrivi `void scambia(int *a, int *b)`.

# Codice
```c
#include <stdio.h>

void scambia(int *a, int *b) {
    // scrivi qui
}

int main(void) {
    int x = 1, y = 2;
    scambia(&x, &y);
    printf("%d %d\n", x, y);
    return 0;
}
```

# Test
```c
int x = 1, y = 2;
scambia(&x, &y);
eq_int("x", x, 2);
eq_int("y", y, 1);
```

# Suggerimenti
1. Serve una variabile d'appoggio: `int t = *a;`
2. Poi `*a = *b; *b = t;`

# Soluzione
```c
#include <stdio.h>

void scambia(int *a, int *b) {
    int t = *a;
    *a = *b;
    *b = t;
}

int main(void) {
    int x = 1, y = 2;
    scambia(&x, &y);
    printf("%d %d\n", x, y);
    return 0;
}
```
