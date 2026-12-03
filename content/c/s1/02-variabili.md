---
title: "Variabili e %d"
type: code
xp: 25
---

# Spiegazione
Una variabile ha un **tipo** che va dichiarato: `int` è un intero. Per stamparla, `printf` usa un **segnaposto**: `%d` per gli interi.

```c
int vite = 3;
vite = vite - 1;
vite += 5;
printf("Vite: %d\n", vite);
```

# Esempio
```c
int oro = 50;
oro += 10;
printf("Oro: %d\n", oro);
```

# Esercizio
Crea `monete` con 20, aggiungi 15, raddoppia e stampa `Monete: 70`.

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
Monete: 70
```

# Suggerimenti
1. `int monete = 20;` poi `monete += 15;` e `monete *= 2;`
2. `printf("Monete: %d\n", monete);`

# Soluzione
```c
#include <stdio.h>

int main(void) {
    int monete = 20;
    monete += 15;
    monete *= 2;
    printf("Monete: %d\n", monete);
    return 0;
}
```
