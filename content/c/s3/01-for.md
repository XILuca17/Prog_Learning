---
title: "Il ciclo for"
type: code
xp: 25
---

# Spiegazione
Il `for` ha tre parti: inizio; condizione; passo.

```c
for (int i = 0; i < 3; i++) {
    printf("giro %d\n", i);
}
```

`i++` aumenta di 1.

# Esempio
```c
for (int i = 1; i <= 3; i++) {
    printf("%d\n", i * 10);
}
```

# Esercizio
Stampa i numeri da 1 a 5, uno per riga.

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
1
2
3
4
5
```

# Suggerimenti
1. `for (int i = 1; i <= 5; i++)`
2. Nel ciclo `printf("%d\n", i);`

# Soluzione
```c
#include <stdio.h>

int main(void) {
    for (int i = 1; i <= 5; i++) {
        printf("%d\n", i);
    }
    return 0;
}
```
