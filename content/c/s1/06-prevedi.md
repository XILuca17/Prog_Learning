---
title: "Leggere il codice"
type: predict
xp: 20
---

# Spiegazione
Ricorda: tra interi `/` è intera, `%d` stampa interi, `%.1f` un decimale, e senza `\n` si resta sulla stessa riga.

# Esempio
```c
printf("a");
printf("b\n");
```

# Esercizio
Prevedi esattamente cosa stampa il programma, riga per riga.

# Codice
```c
#include <stdio.h>

int main(void) {
    int x = 7, y = 2;
    printf("%d\n", x / y);
    printf("%d\n", x % y);
    printf("%.1f\n", (double)x / y);
    printf("%d", x);
    printf("%d\n", y);
    printf("%d-%d\n", y * 10, x + y);
    return 0;
}
```

# Suggerimenti
1. `(double)7 / 2` è 3.5.
2. Il quarto `printf` non va a capo.

# Soluzione
```
3
1
3.5
72
20-9
```
