---
title: "Cicli annidati"
type: code
xp: 25
---

# Spiegazione
Per ogni giro del ciclo esterno, quello interno fa tutti i suoi giri:

```c
for (int r = 1; r <= 2; r++) {
    for (int c = 1; c <= 3; c++) {
        printf("%d ", r * c);
    }
    printf("\n");
}
```

# Esempio
```c
for (int i = 1; i <= 3; i++) {
    for (int j = 0; j < i; j++) printf("*");
    printf("\n");
}
```

# Esercizio
Stampa questa piramide rovesciata di 4 righe (con due cicli annidati):

```
****
***
**
*
```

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
****
***
**
*
```

# Suggerimenti
1. Il ciclo esterno scende da 4 a 1.
2. Quello interno stampa tanti `*` quanto vale la riga.

# Soluzione
```c
#include <stdio.h>

int main(void) {
    for (int r = 4; r >= 1; r--) {
        for (int c = 0; c < r; c++) {
            printf("*");
        }
        printf("\n");
    }
    return 0;
}
```
